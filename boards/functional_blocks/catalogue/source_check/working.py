"""Inspect Eagle source exceptions before assigning per-board corrections. No automatic acceptance."""
from collections import defaultdict,Counter
from concurrent.futures import ThreadPoolExecutor
from xml.etree import ElementTree as ET
import sys
from ..ledger.working import ROOT,D,HERE,read,load,put,inventory,digest,check
from ..audit.working import eagle
from ..intake.working import inspect,collect,connected
from ..overlay.working import repair


def investigate(row,decision):
    k=row['short']
    origin=ROOT/'config/part_details'/row['project_id']/'original'
    data=load(D/'analysis'/(k+'.json'))
    result=dict(short=k,batch=row['batch'],project_id=row['project_id'])
    if data['evidence'].get('legacy'):
        return dict(result,outcome='legacy source')
    path=origin/'working.brd'
    with path.open('rb') as f:
        if f.read(2) in (b'\x10\x00',b'\x10\x80'):
            return dict(result,outcome='binary source')
    result['source']={name:digest(origin/name) for name in ('working.brd','working.sch')}
    aliases=dict(data['evidence']['eagle_aliases'],**decision.get('eagle_aliases',{}))
    pcb,sch=eagle(origin,aliases)
    ids=set().union(*pcb.values())
    schematic=set().union(*sch.values())
    if ids==schematic and not data['issues'] and not data['evidence'].get('source_overlay'):
        return dict(result,outcome='same terminal set')
    seen=inspect(row)
    ev,routing,issues=collect(row,seen,decision,{})
    cached={(r,p['number'])for r,pads in ev[3].items()for p in pads if p['number'] and connected(p['net'])}
    result.update(missing_from_copper=sorted(ids-cached),missing_from_source=sorted(cached-ids),
                  missing_from_schematic=sorted(ids-schematic),problems=issues)
    if ids-schematic:
        tree=ET.parse(origin/'working.sch')
        findings=[]
        for r,number in sorted(ids-schematic):
            part=next((p for p in tree.findall('.//parts/part') if aliases.get(p.get('name'),p.get('name'))==r),None)
            if part is None:
                continue
            library=next(x for x in tree.findall('.//libraries/library') if x.get('name')==part.get('library'))
            devices=next(x for x in library.findall('./devicesets/deviceset') if x.get('name')==part.get('deviceset'))
            device=next(x for x in devices.findall('./devices/device') if x.get('name')==part.get('device'))
            for conn in device.findall('connects/connect'):
                if number not in conn.get('pad','').split():
                    continue
                gate=next(x for x in devices.findall('gates/gate') if x.get('name')==conn.get('gate'))
                symbol=next(x for x in library.findall('symbols/symbol') if x.get('name')==gate.get('symbol'))
                pin=next(x for x in symbol.findall('pin') if x.get('name')==conn.get('pin'))
                nets=[n for n,g in pcb.items() if (r,number) in g]
                findings.append(dict(ref=r,number=number,pin=pin.get('name'),gate=gate.get('name'),
                                    direction=pin.get('direction'),pcb=nets))
        result['pin_details']=findings
    if issues:
        try:
            corrected,_,remaining=repair(row,seen,decision,{},ev,issues)
            result.update(outcome='review required' if remaining else 'overlay evidence agrees',
                          remaining=remaining,changes=len(corrected[-1]['source_overlay']['changes']))
        except (ValueError,KeyError) as exc:
            result.update(outcome='review required',reason=str(exc))
    else:
        result['outcome']='verify implicit pin or alias'
    return result


def run(wave,follow=False):
    rows,_,missing=inventory()
    check(not missing,'inventory changed')
    decisions=read(HERE/'decisions.yaml')
    def job(row):
        try:
            if follow:
                import time
                until=time.monotonic()+900
                while not (D/'analysis'/(row['short']+'.json')).exists():
                    if time.monotonic()>=until:
                        raise TimeoutError('awaiting analysis '+row['short'])
                    time.sleep(2)
            return investigate(row,decisions.get(row['short'],{}))
        except Exception as exc:
            return dict(short=row['short'],project_id=row['project_id'],outcome='inspection error',reason=str(exc))
    with ThreadPoolExecutor(max_workers=3) as pool:
        items=[]
        for item in pool.map(job,[r for r in rows if r['wave']==wave and r['source']=='Eagle']):
            items.append(item)
            if follow and item['outcome']!='same terminal set':
                print(item['short'],item['outcome'],flush=True)
            if follow and len(items)%10==0:
                put(D/'source_checks'/(wave+'-progress.json'),dict(counts=dict(Counter(x['outcome'] for x in items)),
                    items={x['short']:x for x in items}))
    check(items,'no Eagle assignments')
    result=Counter(x['outcome'] for x in items)
    put(D/'source_checks'/(wave+'.json'),dict(wave=wave,queue_sha256=digest(D/'queue.csv'),
        counts=dict(result),items={x['short']:x for x in items},
        scope='Advisory scan. Equal terminal sets do not prove net membership. Separate audit and review required.'))
    print(wave,dict(result))
    check(not result['inspection error'],'open inspection errors')


if __name__=='__main__':
    run(sys.argv[1],'--follow' in sys.argv)
