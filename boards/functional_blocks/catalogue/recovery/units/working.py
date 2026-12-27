"""Restore missing sheet locations by joining Eagle gates to KiCad units by physical pins."""
from collections import defaultdict
from xml.etree import ElementTree as ET
from kicad_agents import sexpr as sx
from ...ledger.working import ROOT,base,check,digest

CASES={'16958c':['R14'],'6efdcc':['U5','U6'],'c6430b':['RN1','RN3','RN5'],
       '1ea811':['U1'],'c32ede':['R19'],'c8cbe4':['U1'],'f478e0':['IC3']}


def gates(sch,ref):
    part,=[p for p in sch.findall('./parts/part') if p.get('name')==ref]
    lib,=[lib for lib in sch.findall('./libraries/library') if lib.get('name')==part.get('library')]
    group,=[g for g in lib.findall('./devicesets/deviceset') if g.get('name')==part.get('deviceset')]
    device,=[d for d in group.findall('./devices/device') if d.get('name')==part.get('device')]
    pins=defaultdict(set)
    for c in device.findall('./connects/connect'):
        pins[c.get('gate')].update(c.get('pad').split())
    return {(i,x.get('gate')):pins[x.get('gate')] for i,sheet in enumerate(sch.findall('./sheets/sheet'),1)
            for x in sheet.findall('.//instance') if x.get('part')==ref}


def match(pinset,expected,page):
    result=[key for key,group in expected.items() if group==pinset and key[0]==page]
    check(pinset and len(result)==1,'cannot prove Eagle gate by page and pads')
    return result[0]


def recover(row,report):
    def prop(sym,key):
        return next(p[2] for p in sx.children(sym,'property') if p[1]==key)
    refs=CASES[row['short']]
    original=ROOT/'config/part_details'/row['project_id']/'original/working.sch'
    sch=ET.parse(original).find('.//schematic')
    expected={r:gates(sch,r)for r in refs}
    evidence=dict(original=digest(original),sheets={},changes=[])
    symbols=[dict(s,placements=list(s['placements'])) if s['reference'] in refs else s for s in report['symbols']]
    selected={s['reference']:s for s in symbols if s['reference'] in refs}
    fresh=defaultdict(list)
    seen=set()
    for sheet in report['sheets']:
        name=sheet['source']
        path=base(row)/'original_converted'/name
        data=sx.load(path)
        evidence['sheets'][name]=digest(path)
        for sym in sx.children(data,'symbol'):
            ref=prop(sym,'Reference')
            if ref not in refs:
                continue
            s=selected[ref]
            unit=sx.child(sym,'unit')[1]
            project,=sx.children(sx.child(sym,'instances'),'project')
            inst,=sx.children(project,'path')
            check(project[1]=='working' and sx.child(inst,'reference')[1]==ref
                  and sx.child(inst,'unit')[1]==unit,'instance path mismatch')
            check(sx.child(sym,'lib_id')[1]==s['symbol'] and prop(sym,'Value')==s['value'],'changed symbol')
            lib,=[x for x in sx.children(sx.child(data,'lib_symbols'),'symbol') if x[1]==s['symbol']]
            pins={sx.child(p,'number')[1] for group in sx.children(lib,'symbol')
                  if group[1].rsplit('_',2)[1]==unit for p in sx.children(group,'pin')}
            page,gate=match(pins,expected[ref],sheet['page'])
            del expected[ref][page,gate]
            check((ref,unit) not in seen,'duplicate unit')
            seen.add((ref,unit))
            place=dict(page=page,at_mm=list(map(float,sx.child(sym,'at')[1:3])),unit=unit,reference=ref,value=s['value'])
            fresh[ref].append(place)
            if place not in s['placements']:
                s['placements'].append(place)
                evidence['changes'].append(dict(placement=place,gate=gate,pins=sorted(pins),uuid=sx.child(sym,'uuid')[1]))
    for ref in refs:
        s=selected[ref]
        check(not expected[ref] and len(fresh[ref])==len(s['placements']),'unexpected placement drift')
        s['pages']=sorted({p['page'] for p in fresh[ref]})
    return symbols,evidence
