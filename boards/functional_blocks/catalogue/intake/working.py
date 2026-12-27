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
    from ..component_check.working import review_match,REVISIT
    if row['short'] in REVISIT or row.get('wave') in ('K','L'):
        reason=review_match(r.get('value') or '',part)
        if reason:
            return reason
    if 'sot_23_' in part and part.endswith('_bss138'):
        package=re.sub('[^A-Z0-9]','',fp.upper())
        if package.startswith('SC70'):
            return 'SC70 footprint conflicts with SOT-23 BSS138 match'
        if package.startswith('SOT363') and len(pads)==6:
            return 'Dual six-pad SOT-363 footprint conflicts with single SOT-23 BSS138 match'
        if len(pads)!=3:
            return 'Physical pad count differs from three-pin BSS138 match'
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
    elif sch.get('legacy') and not sch.get('proof'):
        issues.append('legacy terminal groups recovered, schematic positions and units unverified')
    bom={}
    alternatives=[]
    site_evidence=None
    isolated={}
    if (b/'presentation/bom.csv').exists():
        with (b/'presentation/bom.csv').open(encoding='utf-8-sig',newline='') as f:
            for r in csv.DictReader(f):
                ref=r['reference']
                if row['short']=='bd9b26' and (sch or {}).get('proof') and ref=='J2':
                    alternatives.append(r)
                    continue
                if ref in bom:
                    issues.append('repeated BOM reference '+ref)
                bom[ref]=r
    else:
        issues.append('missing BOM')
    if alternatives:
        from ..recovery.sites.working import confirm
        site_evidence=confirm(row,alternatives,pads,route,sch)
        isolated=site_evidence['isolated']
        bom['J2']=next(r for r in alternatives if r['footprint']==site_evidence['schematic'])
    if set(bom)!={r['reference'] for r in cad['components']}:
        issues.append('BOM and CAD reference sets disagree')
    symbols=(sch or {}).get('symbols',[])
    from ..recovery.units.working import CASES as UNIT_CASES,recover
    recovered=None
    if row['short'] in UNIT_CASES:
        symbols,recovered=recover(row,sch)
    from ..recovery.shield.working import CASES as SHIELDS,verify as verify_shield
    shield=verify_shield(row,symbols,pads) if row['short'] in SHIELDS else None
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
            if shield and ref in SHIELDS[row['short']] and number=='S1':
                net='GND'
            mapped=[x for x in pads[ref] if x['number']==number]
            nets=sorted({x['net'] for x in mapped if x['net']})
            pins.append(dict(pin=number,name=p.get('name'),unit=p.get('unit'),net=net,pcb_nets=nets))
            if not mapped:
                issues.append('missing pad '+'.'.join(term))
            if connected(net):
                groups[net].add(term)
                if len(nets)!=1 or not connected(nets[0]) or aliases.setdefault(net,nets[0])!=nets[0]:
                    issues.append('split or absent net '+net+' at '+'.'.join(term))
            elif any(connected(n) and isolated.get(n)!=net for n in nets):
                issues.append('unexpected copper '+'.'.join(term))
    if sch:
        for net,terms in groups.items():
            mismatch=terms ^ copper.get(aliases.get(net),set())
            if mismatch:
                issues.append('terminal difference '+net+' '+str(sorted(mismatch)))
        extra={n for n in copper if connected(n)}-set(aliases.values())-isolated.keys()
        if extra:
            issues.append('unmapped nets '+str(sorted(extra)))
    from ..pinless.working import inspect as pinless
    samples,non_electrical=pinless(row,bom,pads,parts)
    if row['short']=='4ccab6':
        original=ROOT/'config/part_details'/row['project_id']/'original'
        ruler=ET.parse(original/'working.brd')
        examples={x.get('name'):x.get('package') for x in ruler.findall('.//board/elements/element')
            if x.get('library')=='Reference Ruler' and x.get('value')=='' and x.get('name').startswith('E$')}
        symbols={x.get('name') for x in ET.parse(original/'working.sch').findall('.//schematic/parts/part')}
        attached={x.get('element') for x in ruler.findall('.//board/signals/signal/contactref')}
        ids=sorted(examples.keys() & bom.keys())
        check(len(examples)==60 and len(ids)==33 and not examples.keys() & (symbols|attached|parts.keys())
              and sum(len(pads[r]) for r in ids)==155 and all(pads[r] and not bom[r]['value']
              and not any(p['net'] for p in pads[r]) for r in ids),'Reference Ruler samples changed')
        samples={r:dict(package=examples[r],library='Reference Ruler',pads=pads[r]) for r in ids}
    unbound=[]
    for ref,ps in sorted(pads.items()):
        for p in ps:
            term=(ref,p['number'])
            if term in used:
                continue
            used.add(term)
            unbound.append([ref,p['number'],p['net']])
            if ref in samples or ref in non_electrical:
                continue
            if p['net'] or (ref in bom and ref not in parts and p['number']) or (not sch and p['number'] and ref not in pad_aliases):
                parts.setdefault(ref,dict(symbol='',placements=[],pins=[],value='',footprint=''))['pins'].append(
                    dict(pin=p['number'],name='',net=p['net'],unit='PCB',pcb_nets=[p['net']] if p['net'] else [],pcb_only=True))
    missing=sorted(set(bom)-parts.keys()-samples.keys()-non_electrical.keys())
    lenses={'c34e50':('K5','/b2ff9936-0a40-4dbc-9ae6-fdf8f5a4981a'),
            '177d20':('K5','/b2ff9936-0a40-4dbc-9ae6-fdf8f5a4981a'),
            '69b36d':('K2','/bfeadbcb-526c-43a6-b7fe-4e2f50efd84c')}
    if row['short'] in lenses:
        lens,link=lenses[row['short']]
        from kicad_agents import sexpr as sx
        source_pcb=ROOT/'config/part_details'/row['project_id']/'original/working.kicad_pcb'
        board=sx.load(source_pcb)
        footprint=next(f for f in sx.board_footprints(board) if sx.child(f,'path') and
            sx.child(f,'path')[1]==link)
        mounts=list(sx.children(footprint,'pad'))
        check(missing==[lens] and ignored.get(lens)=='PIR_lens' and bom[lens]['footprint']==footprint[1]
              and len(mounts)==4 and all(not m[1] and m[2]=='thru_hole' and not sx.child(m,'net') for m in mounts),
              'lens mounting evidence changed')
        non_electrical[lens]=dict(bom[lens],reason='Pinless PIR lens. Four unnumbered through holes without assigned nets.')
        missing=[]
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
    binary=False
    if eagle.exists():
        with eagle.open('rb') as stream:
            binary=stream.read(2) in (b'\x10\x00',b'\x10\x80')
    if binary:
        issues.append('Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.')
    elif eagle.exists():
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
    if recovered:
        provenance['recovered_placements']=recovered
    if shield:
        provenance['grounded_shields']=shield
    if site_evidence:
        provenance['alternative_footprints']=site_evidence
    if (sch or {}).get('proof'):
        provenance['placed_legacy']=sch['proof']
    if samples:
        provenance['package_samples']=samples
    if non_electrical:
        provenance['mechanical_bom']=non_electrical
    routing=dict(scope='Whole PCB net segments in mm. Excludes zones, arcs and via barrels. No continuity claim.',
        aliases=aliases,routes=route,pcb_only=unbound)
    return (b,cad,signals,pads,parts,ignored,provenance),routing,issues
