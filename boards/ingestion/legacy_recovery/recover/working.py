"""Build isolated symbol recovery packets. Never promote generated data to source."""
import argparse
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import time
from kicad_agents.work_queue import queue_lock
from boards.ingestion.legacy_schematic.working import convert
from .sources import WORK,BASE,load,queue,require,get,put,sha
from .select import Lookup,make_cache,execute
from .check import compare
from .compat import sheet_copy,conversion_cache


def utc():
    return datetime.now(timezone.utc).isoformat()


def trial(item,lk,*,area='boards'):
    key=item['key']
    t=time.monotonic()
    record=dict(key=key,repo=item['repo'],revision=item['revision'],path=item['path'],
                priority=item['priority'],status='deferred',started=utc(),files={})
    folder=WORK/area/key
    folder.mkdir(exist_ok=True,parents=True)
    try:
        src=WORK/'sources'/(key+'.json')
        if not src.exists():get(item)
        original=load(src)
        x=load(BASE/'requests'/(key+'.json'))
        require(all(x[k]==record[k]==original[k] for k in ['key','repo','revision']),'Pin drift')
        if original.get('warning'):record['warning']=original['warning']
        def data(ext):
            f=original['files'][ext]
            b=(WORK/'objects'/f['blob']).read_bytes()
            require(sha(b)==f['sha256'],'Changed source '+ext)
            return b
        pcb=data('.kicad_pcb')
        raw=data('.sch')
        require(x['sha256']==sha(raw) and x['used'] and not x['children'],'Invalid sheet evidence')
        rows=[lk.choices(x,n,pcb) for n in x['used']]
        record.update(symbols=len(rows),multiple=sum(r['alternatives']>1 for r in rows),
                      ties=sum(r['tied']>1 for r in rows),external=sum(r['rank'][1]>=3 for r in rows))
        with TemporaryDirectory(dir=WORK) as tmp:
            d=Path(tmp)
            diagnostic,changes=sheet_copy(raw)
            record['diagnostic_changes']=changes
            (d/'working.sch').write_bytes(diagnostic)
            cache=make_cache(d,rows)
            put(d/'evidence.json',dict(original=original,symbols=rows,original_cache=False,
                note='Existing definitions only. Namespace changes and format conversion. Verify editions before promotion.'))
            def preserve(names):
                for name in names:
                    p=d/name
                    if p.exists():
                        b=p.read_bytes()
                        target=folder/name
                        if target.exists():require(target.read_bytes()==b,'Prior recovery differs '+name)
                        else:put(target,b)
                        record['files'][name]=sha(b)
            preserve(['working-cache.lib','legacy-members.lib','working-cache.kicad_sym','evidence.json'])
            record['status']='candidate'
            diagnostic_cache=conversion_cache(cache,d/'comparison.kicad_sym')
            record['inline_power_alias']=diagnostic_cache!=cache
            translated,refs=convert(d/'working.sch',diagnostic_cache)
            sheet=d/'working.kicad_sch'
            sheet.write_text(translated,encoding='utf8')
            listing=d/'connections.xml'
            execute('sch','export','netlist','--format','kicadxml','-o',listing,sheet)
            result=compare(pcb,listing,refs)
            put(d/'comparison.json',result)
            preserve(['comparison.json'])
            if result['status']=='pin_match':
                preserve(['working.kicad_sch','connections.xml'])
            record.update(status=result['status'],pins=result['pins'],nets=result['nets'])
    except Exception as exc:
        record['reason']=type(exc).__name__+' '+str(exc)[:320]
    record.update(finished=utc(),seconds=round(time.monotonic()-t,2))
    put(folder/'result.json',record)
    with (WORK/'events.jsonl').open('a',encoding='utf8') as fp:print(json.dumps(record),file=fp)
    return record


def run():
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--first',action='store_true')
    opts=args.parse_args()
    lk=Lookup()
    WORK.mkdir(parents=True,exist_ok=True)
    with queue_lock(WORK):
        todo=[x for x in queue() if x['priority']< (1 if opts.first else 4)]
        if not opts.first:
            for x in queue():
                if x['priority']!=4 or not x.get('missing'):continue
                request=load(BASE/'requests'/(x['key']+'.json'))
                try:
                    for name in request['used']:lk.choices(request,name,b'')
                except ValueError:continue
                todo.append(x)
        ledger={}
        for i,item in enumerate(todo,1):
            key=item['key']
            p=WORK/'boards'/key/'result.json'
            if p.is_file():
                r=load(p)
                require(all(r[k]==item[k]for k in ('key','repo','revision','path')),'Checkpoint identity drift')
                require(all(sha((p.parent/n).read_bytes())==h for n,h in r['files'].items()),'Checkpoint file drift')
                if ('diagnostic_changes' not in r and r.get('reason','').startswith((
                    'ValueError Paper layout','ValueError Missing or unsupported local alias parent power_+3.3V',
                    'ValueError Ambiguous root annotation #PWR','ValueError Expected single sheet',
                    'ValueError Library nickname mismatch'))):
                    r=trial(item,lk)
            else:
                if (WORK/'stop').exists():break
                r=trial(item,lk)
                print(i,key,r['status'],r.get('reason','')[:100],flush=True)
            ledger[key]=r
            if i%10==0 or i==len(todo) or i==52:
                put(WORK/'ledger.json',ledger)
                print(utc(),i,Counter(r['status'] for r in ledger.values()),flush=True)


if __name__=='__main__':run()
