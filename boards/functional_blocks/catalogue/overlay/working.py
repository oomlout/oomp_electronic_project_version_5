"""Recover contact bindings only where two original CAD sources and exported copper agree."""
from collections import defaultdict
from copy import deepcopy
from xml.etree import ElementTree as ET
from ..ledger.working import check,ROOT
from ..intake.working import collect,connected

TARGETS={'489b92','4afe56','f1f7d9','daddf8','ed1169','ebf53f','1846ab','dc39eb','73382d','8697da'}


def agreed(sch,board,copper):
    def inverse(groups):
        output={}
        for name,keys in groups.items():
            for k in keys:
                check(k not in output,'multiple source net assignments')
                output[k]=name
        return output
    def signature(groups):
        return sorted(sorted(g) for g in groups.values() if g)
    check(signature(sch)==signature(board)==signature(copper),'source or copper disagreement')
    inverse(copper)
    inverse(board)
    return inverse(sch)


def repair(row,seen,decision,spec,evidence,issues):
    check(row['source']=='Eagle' and issues,'expected Eagle diagnostic')
    folder=ROOT/'config/part_details'/row['project_id']/'original'
    aliases=evidence[-1]['eagle_aliases']
    pcb=defaultdict(set)
    for signal in ET.parse(folder/'working.brd').iterfind('.//board/signals/signal'):
        for p in signal.findall('contactref'):
            ref=p.attrib['element']
            pcb[signal.attrib['name']].add((aliases.get(ref,ref),p.attrib['pad']))
    sch=defaultdict(set)
    src=ET.parse(folder/'working.sch')
    devices={}
    for lib in src.findall('.//schematic/libraries/library'):
        for ds in lib.findall('devicesets/deviceset'):
            for device in ds.findall('devices/device'):
                devices[lib.get('name'),ds.get('name'),device.get('name')]=device
    refs={p.attrib['name']:devices[p.get('library'),p.get('deviceset'),p.get('device')]
        for p in src.findall('.//schematic/parts/part')}
    for net in src.findall('.//sheet/nets/net'):
        for p in net.iter('pinref'):
            r=p.get('part')
            for c in refs[r].findall('connects/connect'):
                if (p.get('pin'),p.get('gate'))==(c.get('pin'),c.get('gate')):
                    for n in c.attrib['pad'].split():
                        sch[net.attrib['name']].add((aliases.get(r,r),n))
    copper=defaultdict(set)
    for ref,pads in evidence[3].items():
        for pad in pads:
            if connected(pad['net']) and pad['number']:
                copper[pad['net']].add((ref,pad['number']))
    from ..implicit.working import expand
    implicit=expand(folder,row['short'],pcb,sch)
    expected=agreed(sch,pcb,copper)
    export=deepcopy(seen[-1])
    changes=[]
    observed=set()
    for sym in export['symbols']:
        r=evidence[-1]['schematic_to_pcb'].get(sym['reference'],sym['reference'])
        for p in sym['pins']:
            pair=(r,p['pin'])
            check(pair not in observed,'ambiguous exported pin')
            observed.add(pair)
            old=p['net']
            name=expected.get(pair,'' if connected(old) else old)
            if old!=name:
                changes.append(dict(ref=r,pin=p['pin'],exported=old,original=name))
                p['net']=name
    check(expected.keys()<=observed and changes,'missing export pins or no correction')
    ev,routing,new_issues=collect(row,(*seen[:-1],export),decision,spec)
    ev[-1]['source_overlay']=dict(method='Original Eagle device connections, PCB contacts and cached copper agree. Export left unchanged.',
        changes=changes,export_issues=issues)
    if implicit:
        ev[-1]['source_overlay']['implicit_power']=implicit
    return ev,routing,new_issues