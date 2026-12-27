"""Reconstruct serial LED paths only from unambiguous, directional CAD pins."""
from collections import defaultdict
import re
from ..intake.working import connected
from ..ledger.working import check


def trace(d):
    ends=defaultdict(list)
    nodes={}
    drivers=defaultdict(list)
    loads=defaultdict(list)
    parts=d['components']
    for ref,c in parts.items():
        for p in c['pins']:
            if connected(p['net']):
                ends[p['net']].append([ref,p['pin']])
        if not (ref.startswith('LED') or re.search(r'NEOPIXEL|WS28|SK68|APA10|DOTSTAR',c['value'].upper())):
            continue
        pairs=[[p for p in c['pins'] if str(p['name']).upper() in choices] for choices in
               [('DIN','DI','DATA_IN','SDI'),('DOUT','DO','DATA_OUT','SDO')]]
        if any(len(g)!=1 for g in pairs):
            continue
        a,b=[g[0] for g in pairs]
        leaf=a['leaf'].split('/')[0]
        nodes[ref]=dict(ref=ref,block=leaf,input_pin=a['pin'],output_pin=b['pin'],
                        input_net=a['net'],output_net=b['net'],xy_mm=c['pad_centroid_mm'])
        if connected(b['net']):
            drivers[b['net']].append(ref)
        if connected(a['net']):
            loads[a['net']].append(ref)
    if not nodes:
        return []
    def endpoint(ref,net):
        contacts=[]
        for r,pin in ends.get(net,[]):
            if r==ref:
                continue
            item=dict(ref=r,pin=pin)
            if re.fullmatch('R[0-9]+',r) and len(parts[r]['pins'])==2:
                other=[p['net'] for p in parts[r]['pins'] if p['net']!=net]
                if len(other)==1:
                    item.update(value=parts[r]['value'],other_net=other[0],
                                beyond=[x for x in ends.get(other[0],[]) if x[0]!=r])
            contacts.append(item)
        return contacts
    def next_pixel(net):
        if len(drivers.get(net,[]))==len(loads.get(net,[]))==1:
            return loads[net][0]
    seen=set()
    out=[]
    starts=[ref for ref,x in nodes.items() if next_pixel(x['input_net'])!=ref]
    for start in starts+list(nodes):
        if start in seen:
            continue
        order=[]
        current=start
        while current and current not in seen:
            seen.add(current)
            node=nodes[current]
            order.append(node)
            net=node['output_net']
            mapped=d['routing']['aliases'].get(net)
            node['output_segments_mm']=d['routing']['routes'].get(mapped,{}).get('length_mm')
            current=next_pixel(net)
        src=order[0]
        end=order[-1]
        out.append(dict(pixels=order,closed_loop=current==start,
            before=endpoint(start,src['input_net']),after=endpoint(end['ref'],end['output_net'])))
    check(seen==nodes.keys(),'incomplete LED chain')
    return out


def markdown(paths):
    if not paths:
        return ''
    lines=['### Pixel data path','',
           'Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.','']
    def fmt(contacts):
        items=[]
        for p in contacts:
            label=p['ref']+'.'+str(p['pin'])
            if p.get('beyond'):
                label+=' ('+str(p.get('value') or 'resistor')+', other side '+', '.join(r+'.'+str(n) for r,n in p['beyond'])+')'
            items.append(label)
        return ', '.join(items) or 'no further contact on this net'
    for path in paths:
        seq=path['pixels']
        line=' → '.join('['+p['ref']+'](oomp_normalized/presentation/functional_blocks.html#'+p['block']+')' for p in seq)
        lines += [line,'','Input side · '+fmt(path['before']),'','Output side · '+fmt(path['after']),'']
        if path['closed_loop']:
            lines+=['Returns to the first data input.','']
    return '\n'.join(lines)
