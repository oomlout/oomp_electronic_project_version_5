"""Compare original copper and schematic by reference/pin, independent of net names."""
from collections import defaultdict
import json
from xml.etree import ElementTree as ET

from kicad_agents import kicad_sexpr as sx
from .sources import sha,require


def nets(groups):
    return {tuple(sorted(s)) for s in groups if len(s)>1}


def compare(pcb,listing,refs):
    root=sx.parse(pcb.decode('utf-8-sig'))
    require(root[0]=='kicad_pcb','Not a board')
    signals=defaultdict(set)
    pads=set()
    footprints=set()
    unnumbered=defaultdict(int)
    pad_nets=defaultdict(set)
    unmatched=[]
    for position,fp in enumerate(sx.children(root,'module')+sx.children(root,'footprint')):
        ref=sx.property_value(fp,'Reference') or next((t[2] for t in sx.children(fp,'fp_text') if t[1]=='reference'),'')
        numbered=[p for p in sx.children(fp,'pad') if p[1]]
        if not numbered:
            if ref:unnumbered[str(ref)]+=1
            continue
        if ref not in refs and all(net[1] in ('','0') for p in numbered for net in sx.children(p,'net')):
            # There is no corresponding schematic node and no board net. Preserve
            # even repeated pads individually and never classify as a pin match.
            unmatched.extend(dict(index=position,footprint=str(fp[1]),reference=str(ref),number=str(pad[1]))
                             for pad in numbered)
            continue
        require(ref and ref not in footprints,'Missing or duplicate numbered footprint '+ref)
        footprints.add(ref)
        for pad in numbered:
            node=(str(ref),str(pad[1]))
            pads.add(node)
            for net in sx.children(pad,'net'):
                require(len(net)>=2,'Missing net value')
                if net[1] not in ('0',''):
                    signals[net[1]].add(node)
                    pad_nets[node].add(net[1])
    require(not any(len(v)>1 for v in pad_nets.values()),'Pad number spans multiple nets')
    xml=ET.parse(listing)
    parts={p.get('part'):{n.get('num') for n in p.findall('pins/pin')} for p in xml.findall('./libparts/libpart')}
    comp=set()
    pins=set()
    for c in xml.findall('./components/comp'):
        ref=c.get('ref')
        require(ref and ref not in comp,'Duplicate schematic reference')
        comp.add(ref)
        source=c.find('libsource').get('part')
        require(source in parts,'Missing component library '+source)
        pins.update((ref,n) for n in parts[source])
    require(comp=={r for r in refs if not r.startswith('#')},'Export component references differ')
    # Require an actual one-to-one footprint for a reference with zero symbol pins.
    without_pins=comp-{ref for ref,_ in pins}
    mechanical=sorted(ref for ref in without_pins if unnumbered.get(ref)==1 and ref not in footprints)
    footprints.update(mechanical)
    groups=[{(n.get('ref'),n.get('pin')) for n in net.findall('node')} for net in xml.findall('./nets/net')]
    all_nodes=[node for group in groups for node in group]
    require(len(set(all_nodes))==len(all_nodes) and set(all_nodes)<=pins,'Duplicate or undeclared schematic pin')
    schematic=nets(groups)
    copper=nets(signals.values())
    require(copper and schematic,'No multi-terminal nets')
    different_pins=pins^pads
    same_groups=copper==schematic
    exact=same_groups and not different_pins and comp==footprints and not unmatched
    return dict(status='pin_match' if exact else 'net_match_review' if same_groups else 'connectivity_conflict',
        matched_unnumbered=mechanical,
        unconnected_board_only=unmatched,
        pins=len(pins),numbered_pads=len(pads)+len(unmatched),nets=len(copper),connected_pins=sum(map(len,copper)),
        board_sha256=sha(json.dumps(sorted(copper)).encode()),sheet_sha256=sha(json.dumps(sorted(schematic)).encode()),
        unmatched_pins=sorted(pins-pads),unmatched_pads=sorted(pads-pins),
        unmatched_references=sorted(comp^footprints),board_only=sorted(copper-schematic)[:5],sheet_only=sorted(schematic-copper)[:5])
