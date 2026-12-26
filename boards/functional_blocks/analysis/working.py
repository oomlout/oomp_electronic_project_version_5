"""Curated block membership, measured connections and reference-independent comparison keys."""
import csv
import gzip
import json
import re
import xml.etree.ElementTree as ET
from project_config import COMPONENT_URL
from collections import defaultdict, Counter
from hashlib import sha256

from ..common.working import ROOT, read, digest


def check(value, message):
    if not value:
        raise ValueError(message)


def key(data):
    return sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()[:16]


def source(board):
    k = board['id']
    cfg = ROOT/'config/part_details'/k
    definition = read(cfg/'working.yaml')
    manifest = read(cfg/'original/source_manifest.yaml')
    base = ROOT/'parts'/k/'oomp_normalized'
    cache = base/'mcp_assets'
    for f in manifest['files']:
        check(digest(cfg/'original'/f['path']) == f['sha256'], f['path'])
    for parent in (cache/'schematic',cache):
        meta = json.loads((parent/('manifest.json' if parent!=cache else 'routing_manifest.json')).read_bytes())
        for name, expected in meta['files'].items():
            check(digest(parent/name)==expected, name)
    cad = definition['cad']
    check(digest(base/cad['pcb']) == cad['pcb_sha256'] == meta['pcb_sha256'], 'PCB hash')
    schematic = json.loads((cache/'schematic/netlist.json').read_bytes())
    from mcp_server.schematic.export.working import fingerprint, inputs
    check(schematic['board_id']==k and schematic['source_sha256']==fingerprint(*inputs(base)), 'schematic hash')
    signals = json.loads(gzip.decompress((cache/'features.json.gz').read_bytes()))
    pads = defaultdict(list)
    for net,features in signals.items():
        for p in features:
            if p['kind']=='pad':
                pads[p['reference']].append(p)
    with (base/'presentation/bom.csv').open(encoding='utf-8-sig',newline='') as f:
        bom = {r['reference']:r for r in csv.DictReader(f)}
    check(set(bom)=={r['reference'] for r in cad['components']}, 'BOM references')
    eagle = cfg/'original/working.brd'
    marks = [e.text for e in ET.parse(eagle).findall('.//board/plain/text')
             if re.fullmatch('v[0-9]+',e.text or '')] if eagle.exists() else []
    origin = cad['origin']
    components = {}
    schematic_only = {}
    for symbol in schematic['symbols']:
        ref = symbol['reference']
        if not symbol['pins']:
            schematic_only[ref] = symbol['value']
            continue
        row = bom.get(ref,{})
        check(pads[ref],f'no pads for {ref}')
        locations = [p['position'] for p in pads[ref]]
        centre = [round(sum(v[i] for v in locations)/len(locations)-origin[i],4) for i in (0,1)]
        part = row.get('oomp_id') if row.get('status')=='matched' else None
        candidate = None if part else (row.get('candidate') or None)
        identified = part or candidate
        if identified:
            check(re.fullmatch(r'[a-z0-9_]+',identified), 'Unsafe component ID')
        components[ref] = dict(value=row.get('value',symbol['value']), symbol=symbol['symbol'],
             footprint=row.get('footprint',symbol['footprint']), side=row.get('side') or pads[ref][0]['layers'][0],
             pad_centroid_mm=centre, physical_bom=bool(row), oomp_id=part,
             candidate_id=candidate, part_url='https://oom.lt/'+identified if identified else None,
             github_url=COMPONENT_URL.rstrip('/')+'/tree/main/parts/'+part if part else None, placements=symbol['placements'],
             pins=[{k:p.get(k) for k in ('pin','name','unit','net')} for p in symbol['pins']])
    check(set(bom)<=set(components),'missing BOM components')
    for ref, record in components.items():
        for pin in record['pins']:
            mapped = [p for p in pads[ref] if p['number']==pin['pin']]
            check(mapped, (ref,pin))
            pin['pcb_nets'] = sorted({p['net'] for p in mapped if p['net']})
        record['pads'] = [dict(number=p['number'], net=p['net'], angle=p['rotation'], size_mm=p['size'],
                               layers=p['layers'], shape=p['shape'],
                               xy_mm=[round(a-b,4) for a,b in zip(p['position'],origin)]) for p in pads[ref]]
    provenance = dict(manifest=(cfg/'original/source_manifest.yaml').relative_to(ROOT).as_posix(),
                      upstream_commit=manifest.get('upstream_commit'), board_markings=marks,
                      pcb_sha256=cad['pcb_sha256'], schematic_sha256=schematic['source_sha256'],
                      netlist_sha256=digest(cache/'schematic/netlist.json'), routing_sha256=digest(cache/'features.json.gz'),
                      bom_sha256=digest(base/'presentation/bom.csv'))
    return base,cad,signals,pads,components,schematic_only,provenance


def signatures(refs,parts,pins,values):
    # Local role order is curated. Keep pin indices, forget names of nets and absolute board origin.
    links = defaultdict(list)
    geometry = []
    origin = parts[refs[0]]['pad_centroid_mm']
    for index,r in enumerate(refs):
        record = parts[r]
        for p in pins[r]:
            n = p['net']
            pair = [index,p['pin']]
            if not n or n.startswith('unconnected-'):
                n = str(pair)
            links[n].append(pair)
        geometry.append([record['side'],sorted([[p['number'],p['angle'],p['size_mm'],p['shape'],
                        *[round(a-b,3) for a,b in zip(p['xy_mm'],origin)]] for p in record['pads']])])
    shape = sorted(sorted(g) for g in links.values())
    # Strip terminal order only on explicit two-pad, matched chip resistors.
    reversible = [i for i,r in enumerate(refs) if len(parts[r]['pins'])==2
                  and (parts[r]['oomp_id'] or '').startswith('electronic_resistor_')]
    canonical = sorted(sorted([i,'*' if i in reversible else pin] for i,pin in group) for group in shape)
    return dict(topology=key(shape),selection=key(values),circuit=key([shape,values]),
                resistor_symmetric=key([canonical,values]),placement=key(geometry))


def analyze(board, spec, *, evidence=None):
    base,cad,signals,pads,parts,ignored,provenance = evidence if evidence is not None else source(board)
    if spec.get('reference_aliases'):
        provenance['reference_aliases']=spec['reference_aliases']
    blocks = []
    membership = defaultdict(set)
    assigned = Counter()
    for i,(path,label,reftext,detail,*override) in enumerate(spec['nodes']):
        refs = reftext.split() if isinstance(reftext,str) else list(reftext)
        units = spec.get('units',{}).get(i,{})
        pins = {r:[p for p in parts[r]['pins'] if r not in units or p['unit'] in units[r]] for r in refs}
        values = override[0] if override else [parts[r]['value'] or parts[r]['symbol'].split(':')[-1] for r in refs]
        check(len(values)==len(refs),'role count')
        node = f'B{i+1}'
        terminal = defaultdict(list)
        for r in refs:
            check(pins[r],r)
            for p in pins[r]:
                assigned[(r,p['pin'],p['unit'])]+=1
                net = p['net']
                if net and not net.startswith('unconnected-'):
                    membership[net].add(node)
                    terminal[net].append(r+'.'+p['pin'])
        pcb_nets = sorted({n for items in pins.values() for p in items for n in p['pcb_nets']})
        path_parts = path.split('/')
        group = ['functional_block',*path_parts,board['owner'].lower(),spec['family']]
        blocks.append(dict(id=node,label=label,description=detail,category_path=path,design_path=group,
                    primary=refs[0], supporting=refs[1:], units=units, role_values=values,
                    review='inferred', confidence='check_identity' if '?' in label or
                    (board['short']=='6afc22' and 'U1' in refs) else 'pin_evidence',
                    pcb_nets=pcb_nets, terminals=dict(terminal), signatures=signatures(refs,parts,pins,values)))
    expected = Counter((r,p['pin'],p['unit']) for r,v in parts.items() for p in v['pins'])
    check(assigned==expected, f'pin partition mismatch {expected-assigned} {assigned-expected}')
    for block in blocks:
        if spec.get('sheet_windows_mm'):
            block['sheet_window_mm']=spec['sheet_windows_mm'][block['id']]
        if block['id'] in spec.get('nested',{}):
            block['nested']=spec['nested'][block['id']]
        block['ports'] = {n:sorted(membership[n]-{block['id']}) for n in block['terminals'] if len(membership[n])>1}
    diagram = []
    for a,b,label,*nets in spec['edges']:
        for n in nets:
            check(blocks[a]['id'] in membership[n] and blocks[b]['id'] in membership[n],(a,b,label,n))
        diagram.append(dict(nodes=[blocks[a]['id'],blocks[b]['id']], label=label,nets=nets))
    data = dict(schema=1,project_id=board['id'],short=board['short'],title=spec['title'],owner=board['owner'],
                family=spec['family'],era=None,observations=spec['note'],review_required=spec['check'],
                evidence=provenance,coordinates='mm from top left of Edge.Cuts, front view, mean of copper pad centres',
                size_mm=[cad.get('width'),cad.get('height')],blocks=blocks,diagram_links=diagram,
                components=parts,non_electrical_symbols=ignored)
    return data,base,cad,signals,pads
