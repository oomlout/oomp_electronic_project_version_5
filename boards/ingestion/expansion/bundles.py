"""Consolidate electrically parallel leaves only in new, unreviewed intake proposals."""
from collections import Counter,defaultdict
import re


def consolidate(spec,parts):
    """Group co-sheet parts with identical schematic AND PCB endpoints."""
    nodes=spec['nodes']
    uses=Counter(ref for node in nodes for ref in node[2])
    groups=defaultdict(list)
    for i,node in enumerate(nodes):
        if (len(node)!=4 or len(node[2])!=1 or i in spec['units']
                or 'B'+str(i+1) in spec['nested']):continue
        path,_,(ref,),_=node
        if uses[ref]!=1:continue
        if path in ('analog/capacitor','power_supply/bypass') and re.fullmatch('C[0-9]+',ref):
            label='Capacitors' if path=='analog/capacitor' else 'Bypass'
        elif path in ('analog/resistor','analog/rail_bias') and re.fullmatch('R[0-9]+',ref):
            label='Parallel resistors'
        elif path=='test/contact' and re.fullmatch('TP[0-9]+',ref):
            label='Test contacts'
        else:continue
        part=parts[ref]
        pins=part['pins']
        if len(pins)!=(1 if label=='Test contacts' else 2):continue
        if any(not p.get('net') or p['net'].startswith('unconnected-') or
               len(p.get('pcb_nets',[]))!=1 or not p['pcb_nets'][0] for p in pins):continue
        ends=tuple(sorted((p['net'],p['pcb_nets'][0]) for p in pins))
        if len({a for a,b in ends})!=len(pins) or len({b for a,b in ends})!=len(pins):continue
        groups[path,label,part.get('sheet',''),ends].append(i)
    joined={}
    heads={}
    for (path,label,_,ends),group in groups.items():
        if len(group)<2:continue
        refs=[nodes[i][2][0] for i in group]
        nets=[n for n,_ in ends]
        title=' / '.join(n for n in nets if n.upper().lstrip('/') not in ('GND','VSS')) or nets[0]
        note=f"{len(refs)} positions share "+' and '.join(nets)+". Both the sheet and copper agree on the grouping."
        heads[group[0]]=[path,label+' · '+title,refs,note]
        joined.update({i:group[0]for i in group})
    if not heads:return spec
    result=[]
    mapping={}
    for i,node in enumerate(nodes):
        first=joined.get(i,i)
        if first==i:result.append(heads.get(i,node))
        mapping[i]=len(result)-1 if first==i else mapping[first]
    if Counter(r for node in result for r in node[2])!=uses:raise ValueError('Reference loss during consolidation')
    nested={'B'+str(mapping[int(k[1:])-1]+1):v for k,v in spec['nested'].items()}
    units={mapping[i]:v for i,v in spec['units'].items()}
    edges=defaultdict(list)
    for a,b,_,*nets in spec['edges']:
        a,b=sorted((mapping[a],mapping[b]))
        if a!=b:
            for net in nets:
                if net not in edges[a,b]:edges[a,b].append(net)
    links=[[a,b,names[0] if len(names)==1 else str(len(names))+' nets',*names]for (a,b),names in edges.items()]
    return dict(spec,nodes=result,edges=links,nested=nested,units=units,
                derivation=dict(spec['derivation'],parallel_groups=len(heads)))

