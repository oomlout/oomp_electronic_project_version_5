"""Check exported terminal membership and measure whole PCB nets, independent of net labels."""
from collections import defaultdict
import json
import xml.etree.ElementTree as ET
from math import dist
from ..common.working import ROOT, digest
from ..analysis.working import check


def audit(parts, pads, signals):
    schematic, copper = defaultdict(set), defaultdict(set)
    physical, no_net = set(), []
    for ref, items in pads.items():
        for p in items:
            terminal = (ref, p['number'])
            physical.add(terminal)
            if p['net']:
                copper[p['net']].add(terminal)
    used = set()
    aliases = {}
    for ref, part in parts.items():
        for pin in part['pins']:
            term = (ref, pin['pin'])
            used.add(term)
            check(term in physical, ('missing pad', term))
            assigned = {p['net'] for p in pads[ref] if p['number']==pin['pin'] and p['net']}
            net = pin['net']
            if not net or net.startswith('unconnected-'):
                check(not assigned, ('unexpected copper net', term, assigned))
                no_net.append('.'.join(term))
                continue
            check(len(assigned)==1, ('missing or split net', term, assigned))
            pcb = next(iter(assigned))
            check(aliases.setdefault(net, pcb)==pcb, ('split net', net, term))
            schematic[net].add(term)
    for net, pcb in aliases.items():
        check(schematic[net]==copper[pcb], ('terminal mismatch', net, pcb, schematic[net]^copper[pcb]))
    check(set(copper)==set(aliases.values()), 'unmapped PCB net')
    routes = {}
    for net, pcb in sorted(aliases.items()):
        features = signals[pcb]
        by_layer = defaultdict(float)
        for item in features:
            if item['kind']=='segment':
                length = dist(item['start'], item['end'])
                check(abs(length-item['length_mm'])<0.002, ('segment length', pcb))
                by_layer[item['layers'][0]] += length
        routes[net] = dict(pcb=pcb, terminals=sorted('.'.join(t) for t in schematic[net]),
                           segments=sum(f['kind']=='segment' for f in features),
                           vias=sum(f['kind']=='via' for f in features),
                           length_mm=round(sum(by_layer.values()),4),
                           layer_mm={layer:round(value,4) for layer,value in sorted(by_layer.items())})
    return dict(scope='Complete net segment lengths in mm. Excludes zones and via barrels. No continuity claim.',
                terminals=len(used), unassigned_net=sorted(no_net),
                pcb_only=sorted('.'.join(t) for t in physical-used), routes=routes)


def verify_original(data,base):
    """Compare original Eagle PCB contacts and artwork with normalized terminal sets."""
    cache=base/'mcp_assets'
    meta=json.loads((cache/'layers.json').read_bytes())
    check(meta['pcb_sha256']==data['evidence']['pcb_sha256'], 'stale layer source')
    for name in ('F.Cu','B.Cu'):
        layer=meta['layers'][name]
        check(digest(cache/layer['path'])==layer['sha256'],name)
    data['evidence']['layer_manifest_sha256']=digest(cache/'layers.json')
    board=ET.parse(ROOT/'config/part_details'/data['project_id']/'original/working.brd')
    def groups(sets):
        return sorted(sorted(s) for s in sets if s)
    aliases = data['evidence'].get('reference_aliases',{})
    signals=[[aliases.get(c.get('element'),c.get('element'))+'.'+c.get('pad') for c in n.findall('contactref')]
             for n in board.findall('.//board/signals/signal')]
    check(groups(signals)==groups(r['terminals'] for r in data['routing']['routes'].values()),
          ('original terminal groups',data['short']))


def annotate(results, selected):
    """Suggest, never confirm, an equivalent JST footprint despite different corner radii."""
    def footprint(part):
        ps=sorted(part['pads'], key=lambda p:p['number'])
        return (part['footprint'], tuple((p['number'],tuple(p['size_mm']),
                'rect' if p['shape']=='roundrect' else p['shape']) for p in ps),
                tuple(round(dist(a['xy_mm'],b['xy_mm']),3) for i,a in enumerate(ps) for b in ps[i+1:]))
    refs={}
    for data,*_ in results:
        if data['short'] not in selected:
            continue
        for ref,c in data['components'].items():
            if c['oomp_id'] and c['footprint'].endswith(':JST04_1MM_RA'):
                refs.setdefault(footprint(c),{}).setdefault(c['oomp_id'],[]).append(data['short']+'/'+ref)
    for data,base,_,signals,pads in results:
        if data['short'] not in selected:
            continue
        data['routing']=audit(data['components'],pads,signals)
        verify_original(data,base)
        for c in data['components'].values():
            if c['oomp_id'] or c['candidate_id']:
                continue
            matches=refs.get(footprint(c),{})
            if len(matches)==1:
                candidate,examples=next(iter(matches.items()))
                c.update(candidate_id=candidate,part_url='https://oom.lt/'+candidate,
                         candidate_evidence=dict(basis='Same footprint name, pad sizes and pairwise distances. Rectangular versus rounded corners require review.',sources=examples))
