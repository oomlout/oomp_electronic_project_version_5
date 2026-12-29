"""Source-only intake controller with an independent journal."""
from collections import Counter
from datetime import datetime,timezone
from time import monotonic
import argparse,json,shutil

from boards.functional_blocks.catalogue.ledger.working import put
from kicad_agents.work_queue import queue_lock
from .catalogue import CONFIG,ROOT,SITE,D,require,receipt,load,inventory,family
from .transfer import process,register,event,live_proof,utc

PILOT = [7,9,16,22,29]


def restore():
    initial=load(SITE/'initial.json')
    base=load(SITE/'baseline.json')
    require(sorted(base)==initial['ids'],'Incomplete baseline')
    index={}
    for board,(_,_,ids) in base.items():
        register(index,board,ids)
    ledger={}
    path=SITE/'events.jsonl'
    if path.exists():
        for line in path.read_text('utf8').splitlines():
            r=json.loads(line)
            if r.get('status') in ('ingested','deferred','duplicate','already_present','excluded'):
                ledger[r['key']]=r
    for r in ledger.values():
        if r['status']=='ingested':
            register(index,r['id'],r['identities'],r['pcb_blob'])
    expected=set(base)|{r['id'] for r in ledger.values() if r['status']=='ingested'}
    current={p.name for p in (ROOT/CONFIG).iterdir() if p.name.startswith('oomp_project_') and p.is_dir()}
    if current!=expected:
        for path in (SITE/'transactions').glob('*.json'):
            row=load(path)
            if row['id'] in current-expected:
                live_proof(row)
                row.update(status='ingested',recovered=True,utc=utc())
                event(row)
                ledger[row['key']]=row
                register(index,row['id'],row['identities'],row['pcb_blob'])
                expected.add(row['id'])
        require(expected==current,'Review concurrent inventory changes')
    for k,board in list(index.items()):
        if k.startswith('origin:'):
            owner,repo,design=k[7:].split('/',2)
            f=family(owner+'/'+repo,design)
            if f:index.setdefault(f,board)
    return ledger,index


def snapshot(ledger,total,phase):
    initial=load(SITE/'initial.json')
    rows=sorted(ledger.values(),key=lambda r:r['rank'])
    ok=[r for r in rows if r['status']=='ingested']
    stats=Counter(r['status']for r in rows)
    elapsed=(datetime.now(timezone.utc)-datetime.fromisoformat(initial['start'])).total_seconds()
    rate=round(len(ok)*3600/max(elapsed,1),2)
    summary=dict(utc=utc(),start=initial['start'],phase=phase,inventory=total,remaining=total-len(rows),
        projects=len(initial['ids'])+len(ok),elapsed_seconds=round(elapsed,2),unique_per_hour=rate,
        installed_bytes=sum(r['installed_bytes']for r in ok),free_bytes=shutil.disk_usage(ROOT).free,
        counts=stats,by_owner=Counter(r['owner'] for r in ok),by_format=Counter(r['format']for r in ok),
        acquisition_seconds=round(sum(r.get('acquisition_seconds',0)for r in rows),2),
        processing_seconds=round(sum(r.get('seconds',0)for r in rows),2))
    require(len(ok)==len({r['id']for r in ok}),'Duplicate handoff')
    put(SITE/'ledger.json',ledger)
    put(SITE/'summary.json',summary)
    put(SITE/'ready_ids.txt',''.join(r['id']+'\n' for r in ok))
    put(SITE/'deferred.jsonl',''.join(json.dumps(r)+'\n'for r in rows if r['status']=='deferred'))
    lines=['# Source intake','',f"{summary['utc']} · {phase} · {len(rows):,} of {total:,} decisions recorded",'',
           f"**{len(ok):,} additions** · {summary['projects']:,} live definitions · {rate} new IDs per elapsed hour",
           '',f"Installed {summary['installed_bytes']/2**20:.1f} MiB. Remaining disk space {summary['free_bytes']/2**30:.1f} GiB.",
           '', '[Production list](ready_ids.txt) · [Outstanding sources](deferred.jsonl) · [Ledger](ledger.json) · [Timings](summary.json)',
           '', 'Source intake only. No production checks or renders. Elapsed time includes setup and interruptions.',
           '', '| Outcome | Records |','|---|---:|',*[f'| {s} | {n} |'for s,n in sorted(stats.items())],
           f"| Pending | {total-len(rows)} |",'','## Resume from checkout root','',
           r'    .\.venv\Scripts\python.exe -B -u -m boards.ingestion.collect.working --phase '+phase,
           '', '## New definitions by repository owner','', '| Owner | Added |','|---|---:|',
           *[f'| {s} | {n} |' for s,n in summary['by_owner'].most_common()]]
    if phase=='remaining' and not summary['remaining']:
        lines.extend(['','## Source checks','',
            'The production list includes new definitions only. Prior definitions stay in place.',
            'Each source has been checked in staging and after installation. Production is separate.',
            '', '[Repair groups](repairs.json) · [Duplicate evidence](duplicates.jsonl) · [Audit](audit.json) · [Events](events.jsonl)',
            '', 'To finish reconciliation or repeat the hash audit after the intake command, run these from the checkout root.',
            '', r'    .\.venv\Scripts\python.exe -B -u -m boards.ingestion.collect.finish',
            r'    .\.venv\Scripts\python.exe -B -u -m boards.ingestion.collect.audit'])
        groups=Counter(r.get('repair_group','Pending review') for r in rows if r['status']=='deferred')
        lines.extend(['','| Repair | Records |','|---|---:|',*[f'| {s} | {n} |' for s,n in groups.most_common()]])
    put(SITE/'README.md','\n'.join(lines)+'\n')
    print(utc(),len(rows),dict(stats),rate,'new per hour',flush=True)


def attempt(row,index,dry=False):
    start=monotonic()
    result=dict(key=row['key'],rank=row['rank'],owner=row['repository'].split('/')[0],repo=row['repository'],
                path=row['path'],revision=row['revision_sha'],started=utc(),lane=row.get('lane','ranked'))
    try:
        v=receipt(row)
        if v.get('decision')=='local analysis' or (v.get('proposed_id') and row['rank']<=5):
            process(v,index,result,dry=dry)
        else:
            result.update(status='deferred',reason=v.get('error') or 'Needs source acquisition',
                          action='Review pinned tree for a distinct design or recoverable source pair')
    except Exception as e:
        if (SITE/'transactions'/(row['key']+'.json')).exists():
            raise
        result.update(status='deferred',reason=f'{type(e).__name__} {e}'[:410],
                      action='Check packet against tree and definition before retry')
    if result['status']=='deferred':
        result.setdefault('action','Review revision family and pinned paths')
    result.update(seconds=round(monotonic()-start,3),utc=utc())
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase',required=True,choices=['preview','pilot','staged','remaining'])
    phase=parser.parse_args().phase
    with queue_lock(SITE),queue_lock(D/'supervisor'),queue_lock(D/'maintenance'),queue_lock(D/'acquisition'):
        rows=inventory()
        ledger,index=restore()
        if phase=='remaining':
            from .additional import run
            return run(rows,ledger,index)
        choices=[rows[i-1]for i in PILOT] if phase in ('preview','pilot') else [r for r in rows if r.get('lane')!='siblings']
        if phase=='staged':
            require(all(ledger[rows[i-1]['key']]['status']=='ingested'for i in PILOT),'Check pilot before expansion')
        count=0
        for raw in choices:
            if raw['key'] in ledger:continue
            if (SITE/'stop').exists():break
            row=attempt(raw,index,dry=phase=='preview')
            if phase=='preview':
                print(row['rank'],row['status'],row.get('reason'),row.get('id'),flush=True)
                continue
            event(row)
            ledger[row['key']]=row
            print(row['utc'],row['rank'],row['status'],row.get('id',''),row.get('reason','')[:120],flush=True)
            count+=1
            if count%25==0:snapshot(ledger,len(rows),phase)
        if phase!='preview':snapshot(ledger,len(rows),phase)


if __name__=='__main__':
    main()
