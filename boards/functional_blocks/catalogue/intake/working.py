"""Read immutable source and cached exports. Compare entire net partitions by pad identity."""
import csv, gzip, json, re
import xml.etree.ElementTree as ET
from collections import defaultdict, Counter
from math import dist
from ...analysis.working import check
from ...common.working import ROOT, read, digest
from ..ledger.working import base, packet, HERE, load
from mcp_server.schematic.export.working import inputs, fingerprint


def inspect(row):
    k=row['project_id']
    cfg=ROOT/'config/part_details'/k
    b=base(row)
    cache=b/'mcp_assets'
    sch=cache/'schematic'
    files={}
    def verify(path,expected=None):
        actual=digest(path)
        check(not expected or expected==actual,'stale '+str(path))
        files[path.relative_to(ROOT).as_posix()]=actual
        return actual
    verify(cfg/'working.yaml')
    cad=read(cfg/'working.yaml')['cad']
    original=cfg/'original'
    verify(original/'source_manifest.yaml')
    manifest=read(original/'source_manifest.yaml')
    check(manifest['files'],'empty source manifest')
    for item in manifest['files']:
        verify(original/item['path'],item['sha256'])
    pcb=verify(b/cad['pcb'],cad['pcb_sha256'])
    for folder,name in [(cache,'routing_manifest.json'),(sch,'manifest.json')]:
        if folder==sch and not (sch/'netlist.json').exists():
            continue
        verify(folder/name)
        meta=load(folder/name)
        if folder==cache:
            check(meta['pcb_sha256']==pcb,'routing PCB')
        for file,expected in meta['files'].items():
            verify(folder/file,expected)
    layers=load(cache/'layers.json')
    check(layers['pcb_sha256']==pcb,'layer PCB')
    for name,layer in layers['layers'].items():
        verify(cache/layer['path'],layer['sha256'])
    check('F.Cu' in layers['layers'] and 'B.Cu' in layers['layers'],'copper views')
    schematic=None
    if (sch/'netlist.json').exists():
        schematic=load(sch/'netlist.json')
        check(schematic['board_id']==k and schematic['source_sha256']==fingerprint(*inputs(b)), 'schematic fingerprint')
        verify(sch/'sheets.pdf')
    elif row['wave']=='R':
        from ..recovery.working import legacy
        schematic=legacy(row,verify)
    if (b/'presentation/bom.csv').exists():
        verify(b/'presentation/bom.csv')
    if (packet(row)/'proposal.yaml').exists():
        verify(packet(row)/'proposal.yaml')
    return files,cad,manifest,schematic


def connected(net):
    return bool(net and not net.startswith('unconnected-'))


def match_warning(row,ref,r,pads):
    part=r.get('oomp_id') or ''
    fp=r.get('footprint','').split(':')[-1]
    if part.startswith(('electronic_capacitor_','electronic_resistor_')):
        sizes='0201|0402|0603|0805|1206|1210|2010|2512'
        size=re.search(r'(?<![0-9])('+sizes+r')(?![0-9])',fp)
        if size and re.search('_('+sizes+')_',part) and '_'+size[1]+'_' not in part:
            return 'CAD footprint '+fp+' differs from the BOM case size'
    if part.startswith('electronic_connector_easyc_1_25_mm_pitch_'):
        coords={p['number']:p['position'] for p in pads}
        if all(str(i) in coords for i in range(1,5)):
            pitch=[dist(coords[str(i)],coords[str(i+1)]) for i in range(1,4)]
            if all(abs(v-1)<.01 for v in pitch):
                return 'Contacts 1 through 4 have 1.00 mm pitch. BOM claims 1.25 mm'
    if row['short'] in ('4bd1af','5aa5b4') and ref=='K4':
        return 'Check slide switch classification against the three switch sections in the schematic'


def routes(features,issues):
    groups=defaultdict(set)
    pads=defaultdict(list)
    result={}
    for net,items in features.items():
        by_layer=defaultdict(float)
        counts=Counter()
        for p in items:
            counts[p['kind']]+=1
            if p['kind']=='pad':
                pads[p['reference']].append(p)
                if net:
                    groups[net].add((p['reference'],p['number']))
            if p['kind']=='segment':
                length=dist(p['start'],p['end'])
                check(abs(length-p['length_mm'])<.002,'segment length '+net)
                by_layer[p['layers'][0]]+=length
        result[net]=dict(segments=counts['segment'],vias=counts['via'],zones=counts['zone'],
            length_mm=round(sum(by_layer.values()),4),layer_mm={k:round(v,4) for k,v in by_layer.items()},
            terminals=sorted('.'.join(t) for t in groups.get(net,[])))
        if net.startswith('unconnected-') and (len(groups[net])>1 or counts['segment'] or counts['via']):
            issues.append('generated NC has other terminals or routing '+net)
    return pads,groups,result


def collect(row,inputs_read,decision,spec):
    files,cad,manifest,sch=inputs_read
    b=base(row)
    issues=[]
    signals=json.loads(gzip.decompress((b/'mcp_assets/features.json.gz').read_bytes()))
    pad_aliases={}
    for items in signals.values():
        for p in items:
            if p['kind']=='pad' and p['reference'] in ('','>NAME'):
                ref='@pad_'+str(len(pad_aliases)+1)
                pad_aliases[ref]=dict(reference=p['reference'],position=p['position'],number=p['number'])
                p['reference']=ref
    pads,copper,route=routes(signals,issues)
    if not cad.get('outline'):
        issues.append('missing board outline')
    if not sch:
        issues.append('missing schematic export')
    elif sch.get('legacy'):
        issues.append('legacy terminal groups recovered, schematic positions and units unverified')
    bom={}
    if (b/'presentation/bom.csv').exists():
        with (b/'presentation/bom.csv').open(encoding='utf-8-sig',newline='') as f:
            for r in csv.DictReader(f):
                ref=r['reference']
                if ref in bom:
                    issues.append('repeated BOM reference '+ref)
                bom[ref]=r
    else:
        issues.append('missing BOM')
    if set(bom)!={r['reference'] for r in cad['components']}:
        issues.append('BOM and CAD reference sets disagree')
    symbols=(sch or {}).get('symbols',[])
    rename=decision.get('schematic_to_pcb',(sch or {}).get('legacy',{}).get('path_aliases',{}))
    origin=cad.get('origin',[0,0])
    parts={}
    ignored={}
    used=set()
    groups=defaultdict(set)
    aliases={}
    for s in symbols:
        ref=rename.get(s['reference'],s['reference'])
        if not s['pins']:
            ignored[ref]=s['value']
            continue
        if ref in parts:
            issues.append('duplicate symbol '+ref)
        pins=parts.setdefault(ref,dict(schematic_reference=s['reference'],symbol=s['symbol'],
            sheet=s['sheet'],placements=s['placements'],pins=[],value=s['value'],footprint=s['footprint']))['pins']
        for p in s['pins']:
            number=p['pin']
            term=(ref,number)
            used.add(term)
            net=p['net']
            mapped=[x for x in pads[ref] if x['number']==number]
            nets=sorted({x['net'] for x in mapped if x['net']})
            pins.append(dict(pin=number,name=p.get('name'),unit=p.get('unit'),net=net,pcb_nets=nets))
            if not mapped:
                issues.append('missing pad '+'.'.join(term))
            if connected(net):
                groups[net].add(term)
                if len(nets)!=1 or not connected(nets[0]) or aliases.setdefault(net,nets[0])!=nets[0]:
                    issues.append('split or absent net '+net+' at '+'.'.join(term))
            elif any(connected(n) for n in nets):
                issues.append('unexpected copper '+'.'.join(term))
    if sch:
        for net,terms in groups.items():
            mismatch=terms ^ copper.get(aliases.get(net),set())
            if mismatch:
                issues.append('terminal difference '+net+' '+str(sorted(mismatch)))
        extra={n for n in copper if connected(n)}-set(aliases.values())
        if extra:
            issues.append('unmapped nets '+str(sorted(extra)))
    unbound=[]
    for ref,ps in sorted(pads.items()):
        for p in ps:
            term=(ref,p['number'])
            if term in used:
                continue
            used.add(term)
            unbound.append([ref,p['number'],p['net']])
            if p['net'] or (ref in bom and ref not in parts and p['number']) or (not sch and p['number'] and ref not in pad_aliases):
                parts.setdefault(ref,dict(symbol='',placements=[],pins=[],value='',footprint=''))['pins'].append(
                    dict(pin=p['number'],name='',net=p['net'],unit='PCB',pcb_nets=[p['net']] if p['net'] else [],pcb_only=True))
    missing=sorted(set(bom)-parts.keys())
    if missing:
        issues.append('unassigned BOM '+str(missing))
    for ref,part in parts.items():
        ps=pads[ref]
        r=bom.get(ref,{})
        match=r.get('oomp_id') if r.get('status')=='matched' else None
        cand=None if match else r.get('candidate') or None
        warning=match_warning(row,ref,r,ps) if match else None
        if warning:
            part['match_warning']=warning
            cand,match=match,None
        if match or cand:
            check(re.fullmatch('[a-z0-9_]+',match or cand),'component id '+ref)
        def xy(p):
            return [round(a-b,4) for a,b in zip(p['position'],origin)]
        part.update(value=r.get('value') or part['value'],side=r.get('side') or (ps[0]['layers'][0] if ps else ''),
            footprint=r.get('footprint') or part['footprint'],physical_bom=bool(r),oomp_id=match,candidate_id=cand,
            pad_centroid_mm=[round(sum(xy(p)[i] for p in ps)/len(ps),4) for i in (0,1)] if ps else [0,0],
            pads=[dict(number=p['number'],net=p['net'],angle=p['rotation'],size_mm=p['size'],layers=p['layers'],
                       shape=p['shape'],xy_mm=xy(p)) for p in ps])
    eagle=ROOT/'config/part_details'/row['project_id']/'original/working.brd'
    original_aliases={**decision.get('eagle_aliases',{}),**spec.get('reference_aliases',{})}
    if eagle.exists():
        doc=ET.parse(eagle)
        original=[]
        for sig in doc.findall('.//board/signals/signal'):
            group=set()
            for x in sig.findall('contactref'):
                ref=x.get('element')
                num=x.get('pad')
                alt=original_aliases.get(ref,ref)
                if alt not in pads and ref+'0' in pads:
                    alt=ref+'0'
                    original_aliases[ref]=alt
                group.add((alt,num))
            if group:
                original.append(sorted(group))
        if sorted(original)!=sorted(sorted(v) for n,v in copper.items() if connected(n) and v):
            issues.append('original Eagle contact groups differ')
    if sch and any(p.get('pcb_only') for c in parts.values() for p in c['pins']):
        issues.append('PCB electrical contacts without schematic membership')
    provenance=dict(files=files,pad_aliases=pad_aliases,pcb_sha256=cad['pcb_sha256'],upstream_commit=manifest.get('upstream_commit'),
        schematic_sha256=(sch or {}).get('source_sha256'),schematic_to_pcb=rename,eagle_aliases=original_aliases,
        sheets=[{k:s.get(k) for k in ('page','name','source','size_mm','buses','wires','placed_units')} for s in (sch or {}).get('sheets',[])],
        warnings=(sch or {}).get('warnings',[]),legacy=(sch or {}).get('legacy'),decision=decision,origin_mm=cad.get('origin'),bom=bom)
    routing=dict(scope='Whole PCB net segments in mm. Excludes zones, arcs and via barrels. No continuity claim.',
        aliases=aliases,routes=route,pcb_only=unbound)
    return (b,cad,signals,pads,parts,ignored,provenance),routing,issues
