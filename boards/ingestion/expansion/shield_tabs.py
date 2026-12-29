"""Identify a single connector shield whose tabs are joined only to each other."""
from collections import Counter,defaultdict
from math import dist


def tab_graph(items,ref,number):
    pads=[x for x in items if x['kind']=='pad']
    segments=[x for x in items if x['kind']=='segment']
    if len(items)!=len(pads)+len(segments) or len(pads)<2 or not segments:return False
    layers={tuple(x['layers']) for x in segments}
    if len(layers)!=1:return False
    layer=next(iter(layers))
    if len(layer)!=1 or not layer[0].endswith('.Cu'):return False
    if any((x.get('reference'),x.get('number'))!=(ref,number) or layer[0] not in x['layers'] for x in pads):
        return False
    tabs={tuple(p['position']) for p in pads}
    if len(tabs)!=len(pads):return False
    links=defaultdict(set)
    for s in segments:
        a,b=tuple(s['start']),tuple(s['end'])
        if a==b or b in links[a]:return False
        links[a].add(b)
        links[b].add(a)
    if any(len(adj)==1 and p not in tabs for p,adj in links.items()):return False
    seen=set()
    stack=[next(iter(links))]
    while stack:
        node=stack.pop()
        if node not in seen:
            seen.add(node)
            stack.extend(links[node]-seen)
    if len(seen)!=len(links):return False
    # A tab centre may be on a straight run between endpoint pads.
    return all(any(abs(dist(s['start'],p)+dist(p,s['end'])-dist(s['start'],s['end']))<1e-8
                   for s in segments) for p in tabs)


def members(path,net,ref,number,count,tracks):
    from kicad_agents import kicad_sexpr as sx
    tree=sx.parse(path.read_text('utf-8-sig'))
    names={n[1]:n[2] for n in sx.children(tree,'net') if len(n)>2}
    def on_net(obj):
        return any(net in (names.get(n[1]),*n[1:]) for key in ('net','net_name') for n in sx.children(obj,key))
    if any(on_net(x) for key in ('via','arc','zone') for x in sx.children(tree,key)):return False
    if sum(on_net(x) for x in sx.children(tree,'segment'))!=tracks:return False
    owners=[]
    for fp in sx.children(tree,'footprint')+sx.children(tree,'module'):
        refs=[p[2] for k in ('fp_text','property') for p in sx.children(fp,k)
              if len(p)>2 and p[1].lower()=='reference']
        if any(on_net(x) for x in sx.children(fp,'zone')):return False
        for p in sx.children(fp,'pad'):
            if on_net(p):owners.append((refs,p[1]))
    return owners==[([ref],number)]*count


def evidence(pin,ref,nets,signals,sheet_counts,original,converted):
    number=pin['pin']
    net=f'Net-({ref}-Pad{number})'
    label=pin.get('net')
    if (nets!=[net] or (pin.get('name') or '').upper()!='SHIELD' or
        'no_connect' not in (pin.get('electrical_type') or '').split('+') or
        sheet_counts.get(label)!=1 or label!=f"unconnected-({ref}-{pin['name']}-Pad{number})"):
        return None
    items=signals.get(net,[])
    if not tab_graph(items,ref,number):return None
    counts=Counter(p['kind'] for p in items)
    if not all(members(path,net,ref,number,counts['pad'],counts['segment']) for path in (original,converted)):return None
    return dict(schematic=label,reference=ref,pin=number,original_label=net,counts=dict(counts),
                evidence='The shield tabs connect only to each other. The schematic marks the shield pin unused. Both layouts agree on all tab and trace counts.')

