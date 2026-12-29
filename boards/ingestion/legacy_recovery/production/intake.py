"""Migrate only previously verified recovered inputs, with normal live identity checks."""
from tempfile import TemporaryDirectory
import time,traceback
from kicad_agents.work_queue import queue_lock
from boards.ingestion.collect.catalogue import ROOT,SITE,inventory,require,load,checksum,family,P,read,CONFIG
from boards.ingestion.collect.working import restore,snapshot
from boards.ingestion.collect.transfer import process,event,utc
from boards.ingestion.collect.fetch import Reader,prepare,blob_id
from ..recover.sources import WORK,put,sha
from .library import payload

RUN=WORK/'production'


class Local(Reader):
    def fetch(self,repo,rev,name,blob,size,limit):
        if blob and (WORK/'objects'/blob).is_file():
            raw=(WORK/'objects'/blob).read_bytes()
            require(blob_id(raw)==blob and len(raw)<=limit and size in (None,len(raw)),'Invalid object')
            return raw
        return super().fetch(repo,rev,name,blob,size,limit)


def cohort():
    full=load(WORK/'pin_matches.json')
    marks=load(WORK/'fiducial_review.json')
    checked={r['key']:r['schematic'] for r in load(WORK/'standalone.json')['records']}
    require({r['key']:r['files']['working.kicad_sch'] for r in full}==checked,'Recheck standalone schematics')
    manual={r['key']:r for r in load(WORK/'marks_checked.json')['records']}
    require(set(manual)=={r['key']for r in marks},'Fiducial list changed')
    for r in manual.values():
        require(checksum(WORK/'fiducial_review'/r['key']/'diagnostic/working.kicad_sch')==r['sha256'],'Diagnostic drift')
    require(len(set(checked)|set(manual))==len(full)+len(marks),'Duplicate recovery key')
    pilots=['2637e63f3223',marks[0]['key'],'c15f8a44bc5d',marks[-1]['key']]
    return sorted(full+marks,key=lambda x:pilots.index(x['key']) if x['key'] in pilots else 5)


def reconcile():
    """Record existing family destinations without assigning any replacement ID."""
    from collections import Counter
    import json
    ledger,index=restore()
    report=load(RUN/'intake.json')
    for key,r in report.items():
        if r['status']!='deferred' or r.get('reason')!='Already in live catalogue':continue
        prior=index.get(family(r['repo'],P(r['path']).with_suffix('')))
        if not prior or ledger[key]['status']!='deferred':continue
        design=read(ROOT/CONFIG/prior/'original/source_manifest.yaml')['upstream_design']
        require(design!=str(P(r['path']).with_suffix('')),'Identical upstream path')
        row=dict(r,existing=prior,reason='Existing design family at '+design,
                 repair_group='Revision or identity',action='Compare upstream revisions before assigning another ID',utc=utc())
        event(row)
        report[key]=ledger[key]=row
    put(RUN/'intake.json',report)
    snapshot(ledger,len(inventory()),'remaining')
    put(SITE/'repairs.json',Counter(r['repair_group']for r in ledger.values()if r['status']=='deferred'))
    put(SITE/'duplicates.jsonl',''.join(json.dumps(r)+'\n'for r in ledger.values()if r['status']=='duplicate'))


def main(limit=None,preview=False):
    RUN.mkdir(exist_ok=True)
    rows={v['key']:v for v in inventory()}
    records=cohort()
    reader=Local()
    report={}
    ledger,index=restore()
    for i,r in enumerate(records[:limit],1):
        key=r['key']
        v=rows[key]
        old=ledger[key]
        require(old['revision']==r['revision'] and old['repo']==r['repo'],'Changed pin')
        t=time.monotonic()
        if old['status']=='ingested':
            result=old
        else:
            result={n:old[n]for n in ('key','repo','revision','rank','owner','path','lane','source_pass')}
            result.update(started=utc(),recovery=r['status'])
            try:
                info=payload(r)[0]
                with TemporaryDirectory(dir=RUN) as tmp:
                    from pathlib import Path
                    root=Path(tmp)
                    candidate,path=prepare(v,root,reader,recovery=info)
                    process(candidate,index,result,root,path,dry=preview)
            except Exception as exc:
                result.update(status='deferred',reason=str(exc)[:300])
                put(RUN/'errors'/(key+'.txt'),traceback.format_exc())
            result.update(seconds=round(time.monotonic()-t,3),utc=utc())
            if result['status']=='deferred':
                result.update(action='Review recovery intake evidence and identity',repair_group='Recovered sources')
            if not preview:
                event(result)
                ledger[key]=result
        report[key]=result
        print(i,key,result['status'],result.get('id',''),result.get('reason',''),flush=True)
        if not preview:
            put(RUN/'intake.json',report)
            if i%25==0:snapshot(ledger,len(rows),'remaining')
        if (RUN/'stop').exists():break
    if not preview:
        snapshot(ledger,len(rows),'remaining')
        if limit is None:reconcile()


if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument('--limit',type=int)
    a.add_argument('--preview',action='store_true')
    a.add_argument('--reconcile',action='store_true')
    args=a.parse_args()
    with queue_lock(SITE):
        if args.reconcile:reconcile()
        else:main(args.limit,args.preview)
