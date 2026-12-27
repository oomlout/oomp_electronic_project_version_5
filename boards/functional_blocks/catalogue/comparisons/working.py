"""Cross-vendor evidence for reviewed designs. Never merge IDs or promote an ideal."""
from collections import defaultdict
from ..ledger.working import hash_object,check


def contribution(board,block):
    """Retain pin identities and named interfaces, including anonymous ports' far ends."""
    def identity(c):
        value=c['value']
        if c.get('oomp_id')=='electronic_capacitor_0603_100_nano_farad' and value in ('0.1uF','100n'):
            value='100n'
        return [c['symbol'].split(':')[-1],value,c['footprint'].split(':')[-1],
                c.get('oomp_id'),c.get('candidate_id')]
    def belongs(ref,pin):
        owned=ref in [block['primary'],*block['supporting']] and (
            ref not in block['units'] or pin['unit'] in block['units'][ref])
        if 'leaf' in pin:
            check(owned==(pin['leaf'].split('/')[0]==block['id']),'leaf membership')
        return owned
    contacts=[]
    for ref in [block['primary'],*block['supporting']]:
        c=board['components'][ref]
        pins=[]
        for p in c['pins']:
            if not belongs(ref,p):
                continue
            n=p.get('net') or ''
            net='NC' if not n or n.startswith('unconnected-') else n
            external=n in block['ports']
            peers=[]
            if external and n.startswith(('Net-(','N$')):
                for r,other in board['components'].items():
                    for pin in other['pins']:
                        if pin.get('net')==n and not belongs(r,pin):
                            peers.append([identity(other),pin['pin'],pin.get('name'),pin.get('unit')])
            pins.append([p['pin'],p.get('unit'),p.get('name'),net,external,sorted(peers,key=str)])
        contacts.append([identity(c),sorted(pins,key=str)])
    return hash_object([block['category_path'],block['signatures']['circuit'],contacts])


def collect(data,status,owner,groups):
    if status!='complete':
        return
    for b in data['blocks']:
        h=contribution(data,b)
        s=b['signatures']
        groups[h].append(dict(path=b['category_path'],owner=owner,board=data['short'],block=b['id'],
                            part=b['part_id'],placement=s.get('placement'),schematic=s.get('schematic'),
                            routing=s.get('routing'),layout=b['layout']))


def comparisons(groups):
    for h,items in sorted(groups.items()):
        boards={i['board'] for i in items}
        if len(boards)<2:
            continue
        owners=sorted({i['owner'] for i in items})
        parts=sorted({i['part'] for i in items})
        if len(owners)<2 and len(parts)<2:
            continue
        def variants(key):
            return len({i[key] for i in items if i[key]})
        yield dict(path=items[0]['path'],vendors=' '.join(owners),boards=len(boards),
              public_ids=len(parts),placements=variants('placement'),schematics=variants('schematic'),
              route_summaries=variants('routing'),contact_signature=h,
              examples=' '.join(x['board']+'/'+x['block'] for x in items),parts=' '.join(parts))
