"""Trace header contacts to their actual one-net neighbours, preserving named pins and shunts."""
import re
from ..intake.working import connected
from ..rails.working import label


def direct(d):
    parts=d['components']
    routing=d['routing']
    rows=[]
    for h in d.get('header_functions',[]):
        for a in h['assignments']:
            n=a['net']
            if not connected(n):
                continue
            endpoints=[]
            branches=[]
            axis=None
            for r,pad,name in a['peers']:
                peer=parts[r]
                value=peer['value']
                ends=[p['net'] for p in peer['pins'] if p['net']!=n and connected(p['net'])]
                if re.fullmatch(r'[CR]\d+',r) and len(peer['pins'])==2 and len(ends)==1:
                    branches.append(dict(ref=r,value=value,to=ends[0]))
                else:
                    endpoints.append(dict(ref=r,pin=pad,name=name,value=value))
                    if name in ('XOUT','YOUT','ZOUT'):
                        axis=name[0]
            if label(n) in ('return','supply') and not any(
                p['name'] in ('OUT','VOUT','VIOUT','AOUT','SIG','SIGNAL') for p in endpoints):
                continue
            net=routing['aliases'].get(n)
            route=routing['routes'].get(net,{})
            rows.append(dict(ref=h['ref'],pin=a['pin'],block=h['block'],net=n,pcb_net=net,
                axis=axis,peers=endpoints,branches=branches,segments_mm=route.get('length_mm')))
    return rows


def markdown(rows):
    if not rows:
        return ''
    def cell(v):
        return str(v).replace('|','&#124;').replace('<','&lt;').replace('>','&gt;')
    out=['### Signal connections','',
        'Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.','',
        '| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |',
        '|---|---|---|---|---:|']
    for x in rows:
        endpoints=[p['ref']+'.'+str(p['pin'])+(' ('+p['name']+')' if p['name'] and p['name']!=str(p['pin']) else '')
                   for p in x['peers']]
        branches=[p['ref']+' '+str(p['value'])+' to '+p['to'] for p in x['branches']]
        length=x['segments_mm']
        fields=[x['ref']+'.'+str(x['pin']),x['net'],', '.join(endpoints) or '—',', '.join(branches) or '—',
                f'{length:.2f}' if length is not None else '—']
        out.append('| '+' | '.join(map(cell,fields))+' |')
    return '\n'.join(out)
