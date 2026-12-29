"""Restartable sequential local expansion. Only the live integration gate can trigger a sync."""
import argparse
from contextlib import redirect_stdout,redirect_stderr,contextmanager
from datetime import datetime,timezone
import json,os,shutil,sys,subprocess,time,traceback
from pathlib import Path
from .inventory import D,ROOT,LIVE,RECEIPTS,leads,receipt,siblings,read,put
from .working import INDEX,event,process
from .storage import measure
from boards.definitions.sources.working import checksum
from kicad_agents.work_queue import queue_lock

def clock():
    return datetime.now(timezone.utc).isoformat()

def status(v):
    return json.loads(INDEX.read_bytes()).get(v['key'],{}) if INDEX.exists() else {}

def write_log(name,values):
    with (D/name).open('a',encoding='utf-8') as f:
        print(json.dumps({'utc':clock(),**values}),file=f,flush=True)
        os.fsync(f.fileno())

def signature(v):
    board=ROOT/'parts'/v['proposed_id']
    cfg=ROOT/'config/part_details'/board.name
    files=[board/'README.md',board/'README_AI.md',D/'checks'/(v['key']+'.json')]
    for folder in (cfg,board/'oomp_normalized'):
        files.extend(sorted(f for f in folder.rglob('*') if f.is_file() and f.suffix!='.kicad_prl'))
    return {f.relative_to(ROOT).as_posix():checksum(f) for f in files}

@contextmanager
def provisional_membership(v):
    """Unsealed circuits must not leave a new membership in shared indexes."""
    from hashlib import md5
    from boards.definitions.working import read
    path=ROOT/'config/functional_blocks/pattern_membership.yaml'
    before=path.read_bytes()
    original=read(path)
    short=md5(v['proposed_id'].encode(),usedforsecurity=False).hexdigest()[:6]
    try:
        yield
    except BaseException:
        if path.read_bytes()!=before:
            current=read(path)
            new=[group for group,keys in current.items() if short in keys]
            if len(new)!=1 or new[0] not in original:
                raise ValueError('Concurrent pattern edits. Review '+short)
            current[new[0]].remove(short)
            if current!=original:
                raise ValueError('Concurrent pattern edits. Review '+short)
            put(path,before)
        raise


def legacy_recheck(row):
    return row.get('status')=='partial' and not row.get('legacy_reviewed') and any(
        s in ('Cache-based schematic translation. Review legacy project settings and text positioning.',
              'KiCad reported a board format conversion warning. Check the original zone fills before manufacture.')
        for s in row.get('issues',[]))


def isolated_recheck(row):
    if (row.get('status')!='partial' or row.get('isolated_reviewed') or not row.get('legacy_reviewed')
            or not any(s.startswith(('unexpected copper ','missing pad ')) for s in row.get('issues',[]))):return False
    trial=D/'technical_trials'/(row['key']+'.floating')
    if not trial.exists():return False
    proof=json.loads(trial.read_bytes())
    return (proof.get('key')==row['key'] and proof.get('utc')==row['utc'] and
            proof.get('terminals',0)>0)


def finish(v,*,refresh_legacy=False,refresh_isolated=False):
    from .art import run
    from .checks import audit
    proof=D/'proof'/(v['key']+'.json')
    if proof.exists():
        previous=json.loads(proof.read_bytes())
        if previous['files']!=signature(v):
            raise ValueError('Published files changed after verification. Recheck before refreshing.')
        if not refresh_legacy and not refresh_isolated:return previous['check']
        if refresh_isolated:
            if not isolated_recheck(status(v)):raise ValueError('Missing isolated pad trial')
            if not any(s.startswith(('unexpected copper ','missing pad ')) for s in previous['check']['issues']):
                if not previous['check']['issues']:return previous['check']
                raise ValueError('No isolated pad warning to refresh')
        elif not legacy_recheck(dict(status='partial',issues=previous['check']['issues'])):
            raise ValueError('No prior legacy warning to refresh')
        backup=D/'recovery'/v['key']/('floating_pad' if refresh_isolated else 'legacy_warning')/proof.name
        if not backup.exists():put(backup,proof.read_bytes())
        if backup.read_bytes()!=proof.read_bytes():raise ValueError('Legacy proof differs from backup')
    with provisional_membership(v):
        run(v['batch'],[v['key']])
        checked=audit(v)
        space=measure(v)
        put(proof,dict(verified=clock(),files=signature(v),check=checked,storage=space))
    return checked

def local(v,retry=False):
    old=status(v)
    if old.get('status')=='complete':return
    if not v.get('proposed_id') or (v['batch']>1 and v.get('decision')!='local analysis'):
        error=v.get('error',v.get('decision','Missing receipt'))
        if old.get('status')!='hold' or old.get('error')!=error:
            event(v,'hold',error=error)
        return
    if old.get('status')=='error' and ((v['key']=='c4b466e42d2e' and old.get('error')=='Missing or empty viewer ibom.html')
        or (v['key']=='81ae0771de84' and old.get('error')=='Eagle conversion requires KiCad CLI project import')):
        retry=True
    retry_file=D/'retries'/(v['key']+'.json')
    checkpoint=False
    interrupted_profile=(old.get('status')=='partial' and old.get('stage')=='functions'
                         and not (D/'proof'/(v['key']+'.json')).exists())
    if (old.get('status')=='error' or interrupted_profile) and retry_file.exists():
        request=json.loads(retry_file.read_bytes())
        if request['utc']==old['utc'] and request['revision']==v['revision_sha']:
            checkpoint=request.get('verified_cad',False)
            retry=True
    refresh_legacy=legacy_recheck(old) and (D/'proof'/(v['key']+'.json')).exists()
    refresh_isolated=isolated_recheck(old) and (D/'proof'/(v['key']+'.json')).exists()
    if not retry and not refresh_legacy and not refresh_isolated and old.get('status') in ('error','partial'):
        if old.get('status')=='partial' and (D/'proof'/(v['key']+'.json')).exists():
            try:finish(v)
            except Exception as err:
                event(v,'partial',error=str(err)[:500],stage='revalidation',short=old.get('short'))
        return
    if shutil.disk_usage(ROOT).free<8*2**30:raise RuntimeError('Low local disk space')
    start=time.monotonic()
    if old.get('status') not in ('review','verified locally','partial'):
        from .eligibility import hold_reason
        try:reason=hold_reason(ROOT,v)
        except Exception as err:
            event(v,'error',stage='source',error=str(err)[:500])
            return
        if reason:
            if old.get('status')!='hold' or old.get('error')!=reason:event(v,'hold',stage='eligibility',error=reason)
            return
    stage='cad'
    with (D/'logs'/(v['key']+'.txt')).open('a',encoding='utf8',buffering=1) as log:
        try:
            print(clock(),v['project'],'local pass',flush=True)
            if (refresh_legacy or refresh_isolated or old.get('status') in ('review','verified locally') or old.get('status')=='partial' and old.get('stage')=='functions') and (D/'proposals'/(v['key']+'.json')).exists():
                evidence={k:old[k] for k in ('short','reference','views','empty','components','models','terminals','issues','blocks') if k in old}
            else:
                event(v,'verify')
                with redirect_stdout(log),redirect_stderr(log):
                    evidence=process(v,resume_cad=checkpoint)
                event(v,'review',seconds=round(time.monotonic()-start+(old.get('seconds',0) if checkpoint else 0),2),**evidence)
                old=status(v)
            stage='functions'
            t=time.monotonic()
            with redirect_stdout(log),redirect_stderr(log):
                checked=finish(v,refresh_legacy=refresh_legacy,refresh_isolated=refresh_isolated)
            if refresh_isolated:evidence.update(legacy_reviewed=True,isolated_reviewed=True)
            if refresh_legacy:evidence['legacy_reviewed']=True
            if old.get('status')=='verified locally' and old.get('pattern')==checked['pattern']:return
            evidence.update(terminals=checked['terminals'],blocks=checked['modules'],issues=checked['issues'],nested=checked['nested'],pattern=checked['pattern'])
            stage_name='partial' if checked['issues'] else 'verified locally'
            if checked['issues']:evidence['error']=' | '.join(checked['issues'])[:500]
            event(v,stage_name,seconds=round(old.get('seconds',0)+time.monotonic()-t,2),**evidence)
        except Exception as err:
            traceback.print_exc(file=log)
            fields=dict(seconds=round(time.monotonic()-start,2),stage=stage,error=str(err)[:500])
            if stage=='functions':fields.update(evidence)
            event(v,'partial' if stage=='functions' else 'error',**fields)

def shared_check(batch,stage,module,*options):
    logfile=D/'logs'/f'batch_{batch:03d}_{stage}.txt'
    start=time.monotonic()
    with logfile.open('a',encoding='utf8') as stream:
        print(clock(),stage,flush=True,file=stream)
        code=subprocess.run([sys.executable,'-B','-u','-m','boards.ingestion.expansion.'+module,*options],
                            cwd=ROOT,stdout=stream,stderr=subprocess.STDOUT).returncode
    elapsed=round(time.monotonic()-start,2)
    write_log('batch_events.jsonl',dict(batch=batch,stage=stage,returncode=code,seconds=elapsed,log=logfile.name))
    print(clock(),stage,'passed' if not code else 'failed',logfile.name,elapsed,flush=True)
    return dict(code=code,log=logfile.name,seconds=elapsed)

def inspect_batch(batch,rows,shared=None):
    current=json.loads(INDEX.read_bytes())
    records=[current[v['key']] for v in rows if v['key'] in current]
    from collections import Counter
    common=Counter(v['status'] for v in records)
    missing=Counter()
    models=Counter()
    counts=Counter()
    for r in records:
        if r.get('models'):models.update(r['models'])
        if r.get('components'):
            for key in ('matched_component_count','unmatched_physical_component_count','pcb_footprint_count'):
                counts[key]+=r['components'].get(key,0)
        if r.get('error'):missing[r['error'][:135]]+=1
    report=dict(batch=batch,utc=clock(),states=dict(common),matching=dict(counts),models=dict(models),
                errors=missing.most_common(),seconds=sum(v.get('seconds',0) for v in records),
                free_gib=round(shutil.disk_usage(ROOT).free/2**30,2))
    put(D/'reviews'/('%03d.json'%batch),report)
    print(clock(),batch,common,counts,flush=True)
    from .coverage import collect
    try:
        if not shared:collect()
    except Exception as exc:
        write_log('batch_events.jsonl',dict(batch=batch,stage='coverage',error=str(exc)))
    stages={}
    if shared:
        stages=shared
    elif common['verified locally'] or common['partial']:
        stages['search']=shared_check(batch,'search','indexes')
        if not stages['search']['code']:
            stages['pages']=shared_check(batch,'pages','pages')
            if not stages['pages']['code']:
                stages['unchanged']=shared_check(batch,'unchanged','pages','--verify')
    report.update(shared=stages,shared_failures=[k for k,x in stages.items() if x['code']])
    report['sample']=[dict(key=r['key'],name=r['title'],status=r['status'],seconds=r.get('seconds'),
                       terminals=r.get('terminals'),modules=r.get('blocks'),nested=r.get('nested'),
                       error=r.get('error','')[:250]) for state in ('verified locally','partial','error','hold')
                      for r in sorted((v for v in records if v['status']==state),key=lambda v:-v.get('seconds',0))[:1]]
    put(D/'reviews'/('%03d.json'%batch),report)
    write_log('review_log.jsonl',report)
    if report['shared_failures']:
        print('Shared checks pending for batch',batch,report['shared_failures'],flush=True)
    return stages


def acquire(batch,rows):
    from .acquire import prepare
    from .review import review
    selected=[v for v in rows if v['batch']==batch]
    if batch<3:return
    if all(receipt(v).get('decision') in ('hold','local analysis') for v in selected):return
    with queue_lock(D/'acquisition',wait=True):
        if all(receipt(v).get('decision') in ('hold','local analysis') for v in selected):return
        for v in selected:
            target=RECEIPTS/(v['key']+'.json')
            if target.exists():continue
            try:
                prepare(v)
            except Exception as err:
                put(target,dict(v,decision='hold',error=str(err)))
            write_log('sources.jsonl',dict(batch=batch,key=v['key'],decision=receipt(v)['decision']))
        review(rows,batch)

def batch_run(batch,rows,retry=False):
    selected=[v for v in rows if v['batch']==batch]
    write_log('batch_events.jsonl',dict(batch=batch,stage='start'))
    acquire(batch,rows)
    with queue_lock(D,wait=True):
        for raw in selected:
            if (D/'stop_after_board').exists():return False
            v=receipt(raw)
            if v['key']!=raw['key'] or v['revision_sha']!=raw['revision_sha']:raise ValueError('Receipt drift')
            if v['path'].endswith('.brd') and os.environ.get('KICAD_IMPORT_CLI'):
                os.environ['KICAD_CLI']=os.environ['KICAD_IMPORT_CLI']
            elif os.environ.get('KICAD_STABLE_CLI'):
                os.environ['KICAD_CLI']=os.environ['KICAD_STABLE_CLI']
            local(v,retry)
        failures=[r for r in json.loads(INDEX.read_bytes()).values() if r.get('error') or r.get('issues')]
        put(D/'failures.json',failures)
        inspect_batch(batch,selected)
        write_log('batch_events.jsonl',dict(batch=batch,stage='checkpoint'))
    return True

def resume_prior(rows,first):
    queue=[]
    # A corrected earlier receipt may become eligible between supervisor starts.
    # Replay only those keys, and still inspect the full batch afterwards.
    ledger=json.loads(INDEX.read_bytes()) if INDEX.exists() else {}
    for group in sorted({r['batch'] for r in rows if r['batch']<first}):
        batch_rows=[r for r in rows if r['batch']==group]
        retry_rows=[]
        for raw in batch_rows:
            previous=ledger.get(raw['key'],{})
            if previous.get('status')=='hold' and previous.get('stage')!='eligibility' and receipt(raw).get('decision')=='local analysis':
                retry_rows.append(raw)
            elif (legacy_recheck(previous) or isolated_recheck(previous)) and (D/'proof'/(raw['key']+'.json')).exists():
                retry_rows.append(raw)
            elif previous.get('status')=='error' or (previous.get('stage')=='functions' and previous.get('status')=='partial'):
                path=D/'retries'/(raw['key']+'.json')
                if path.exists() and json.loads(path.read_bytes())['utc']==previous['utc']:retry_rows.append(raw)
        queue.extend(retry_rows)
    pending=D/'pending_recheck.json'
    carry=json.loads(pending.read_bytes()) if pending.is_file() else []
    known={raw['key']:raw for raw in rows}
    keys=list(dict.fromkeys(carry+[raw['key'] for raw in queue]))
    keys.sort(key=lambda k:0 if legacy_recheck(ledger.get(k,{})) or isolated_recheck(ledger.get(k,{})) else 1)
    if not keys:return True
    if any(k not in known for k in keys):raise ValueError('Check pending repair boundary')
    put(pending,keys)
    while keys:
        selected=[known[k] for k in keys[:25]]
        # Keep the supervisor exclusive, but let integration update the ledger
        # between boards. A long repair batch used to starve the ready queue.
        for raw in selected:
            with queue_lock(D,wait=True):
                if (D/'stop_after_board').exists():return False
                v=receipt(raw)
                if v['revision_sha']!=raw['revision_sha'] or v['key']!=raw['key']:raise ValueError('Recovery drift')
                cli=os.environ.get('KICAD_IMPORT_CLI' if v['path'].endswith('.brd') else 'KICAD_STABLE_CLI')
                if cli:os.environ['KICAD_CLI']=cli
                local(v)
        with queue_lock(D,wait=True):
            # These three checks examine every sealed board across every group.
            shared=None
            for group in sorted({r['batch'] for r in selected}):
                batch_rows=[r for r in rows if r['batch']==group]
                shared=inspect_batch(group,batch_rows,shared)
                write_log('batch_events.jsonl',dict(batch=group,stage='rechecked',keys=[r['key'] for r in selected if r['batch']==group]))
            keys=keys[len(selected):]
            put(pending,keys)
    return True

def run(first=1,last=None,retry=False):
    if LIVE==ROOT:raise ValueError('Run in the isolated workspace')
    with queue_lock(D/'supervisor'):
        from .inventory import all_rows,freeze_siblings
        rows=all_rows()
        if not resume_prior(rows,first):return
        for batch in range(first,min(last or rows[-1]['batch'],rows[-1]['batch'])+1):
            if not batch_run(batch,rows,retry):return
        if last or (D/'siblings.json').exists():return
        remaining=freeze_siblings()
        for batch in sorted({v['batch'] for v in remaining[len(rows):] if v['batch']>=first}):
            if not batch_run(batch,remaining,retry):return

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--first',type=int,default=1)
    parser.add_argument('--last',type=int)
    parser.add_argument('--retry',action='store_true')
    args=parser.parse_args()
    run(args.first,args.last,args.retry)
