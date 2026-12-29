"""Run the recovered cohort locally. No rendering or Git actions."""
from contextlib import redirect_stdout,redirect_stderr
from collections import Counter
import argparse, json, time, shutil, traceback
from boards.ingestion.collect.catalogue import ROOT,CONFIG,read,checksum,require,load
from boards.ingestion.collect.transfer import utc,authored
from boards.ingestion.source_check.working import inspect
from kicad_agents.work_queue import activity, queue_lock
from .intake import RUN,cohort,put,sha


def prepare(row):
    from boards.population.working import populate
    from action_run_normalized_eagle import run_action,conversion_inputs,conversion_is_current
    name=row['id']
    board=ROOT/'parts'/name
    cfg=ROOT/CONFIG/name
    require(sha(authored(cfg))==row['authored'] and checksum(cfg/'original/source_manifest.yaml')==row['manifest'],'Changed inputs')
    with activity('Verifying source files and schematic references', indent=4):
        inspect(ROOT,name)
    with activity('Populating board metadata and original files', indent=4):
        populate(ROOT,ROOT/'parts',records=[read(cfg/'working.yaml')])
    run_action(board,'convert')
    require(conversion_is_current(board,conversion_inputs(board)),'Conversion not current')
    run_action(board,'match')
    norm=board/'oomp_normalized'
    saved=norm/'oomp/matches.json'
    data=load(saved)
    require(data['pcb_sha256']==checksum(norm/'original_converted/working.kicad_pcb'),'Stale matches')
    refs=data['references']
    require(refs,'No matching evidence')
    return dict(matches=checksum(saved),catalogue=data['catalogue_sha256'],
        counts=load(norm/'presentation/part_counts.json'),
        decisions=Counter(v['status'] for v in refs.values()),
        pending=bool(load(board/'data_not_in_git/published_sha256.json').get('render_pending')))


def process(args,lane=0):
    area=RUN/args.phase
    area.mkdir(exist_ok=True)
    current=area/('current.json' if not lane else f'current_{lane}.json')
    queue=cohort()
    for i,record in enumerate(queue,1):
        if (i-1)%args.workers!=lane:continue
        key=record['key']
        state=area/(key+'.json')
        if args.only and key not in args.only:continue
        if state.exists() and (not args.retry or load(state)['status']=='ok'):continue
        rows=load(RUN/'intake.json')
        if key not in rows or rows[key]['status']!='ingested':continue
        if (RUN/'stop').exists() or (area/'stop').exists():break
        if shutil.disk_usage(ROOT).free<5*2**30:raise RuntimeError('Disk reserve')
        row=rows[key]
        if args.phase=='build':
            receipt=RUN/'match'/(key+'.json')
            if not receipt.is_file() or load(receipt)['status']!='ok':continue
        t=time.monotonic()
        result=dict(started=utc(),key=key,id=row['id'],phase=args.phase)
        print(result['started'],i,key,row['id'],flush=True)
        log=area/(key+'.log')
        put(current,result)
        with log.open('a',encoding='utf8',buffering=1) as fp,redirect_stdout(fp),redirect_stderr(fp):
            print(result)
            try:
                if args.phase=='match':facts=prepare(row)
                else:
                    from .outputs import finish
                    facts=finish(row,load(receipt))
                result.update(facts,status='ok')
            except Exception as exc:
                traceback.print_exc()
                result.update(status='error',error=(str(exc) or type(exc).__name__)[-520:])
        result.update(seconds=round(time.monotonic()-t,2),finished=utc())
        put(state,result)
        with queue_lock(area/'history',wait=True):
            with (area/'events.jsonl').open('a',encoding='utf8') as f:print(json.dumps(result),file=f)
        print(i,key,result['seconds'],result['status'],str(result.get('error',result.get('decisions','')))[:185],flush=True)
    put(current,{})


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=('match','build'))
    parser.add_argument('--retry',action='store_true')
    parser.add_argument('--only',nargs='+')
    parser.add_argument('--workers',type=int,choices=(1,2),default=1)
    parser.add_argument('--wait',action='store_true',help='Wait for the current pass to release the stage lock')
    args=parser.parse_args()
    with queue_lock(RUN/args.phase,wait=args.wait):
        if args.workers==1:process(args)
        else:
            require(args.phase=='build','Use a single matcher')
            from concurrent.futures import ProcessPoolExecutor
            with ProcessPoolExecutor(args.workers) as pool:
                jobs=[pool.submit(process,args,lane) for lane in range(args.workers)]
                for job in jobs:job.result()
