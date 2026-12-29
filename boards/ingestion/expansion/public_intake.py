"""Retry scope-only holds in original rank order, preserving prior evidence and identity gates."""
import json
from collections import Counter
from .inventory import all_rows,receipt,D,ROOT,LIVE,RECEIPTS,put,read
from .acquire import prepare
from .review import assess
from .cycle import write_log
from .public_hardware import SCOPE_HOLDS
from kicad_agents.work_queue import queue_lock

def backup(site,path):
    if path.exists():
        old=site/path.parent.name/path.name
        if not old.exists():put(old,path.read_bytes())

def run():
    rows=all_rows()
    index=json.loads((D/'baseline.json').read_bytes())
    counts=Counter()
    for f in (D/'identity').glob('*.json'):
        record=json.loads(f.read_bytes())
        if record.get('reason'):continue
        for name in record['identities']:index.setdefault(name,[record['board']])
    for batch in sorted({r['batch'] for r in rows}):
        with queue_lock(D/'acquisition',wait=True):
            for raw in rows:
                if raw['batch']!=batch:continue
                k=raw['key']
                f=RECEIPTS/(k+'.json')
                site=D/'recovery'/k/'public_hardware'
                v=receipt(raw)
                previous=site/'acquired'/f.name
                if v.get('decision')=='local analysis':
                    path=D/'identity'/f.name
                    if path.exists():
                        saved=json.loads(path.read_bytes())
                        for name in saved.get('identities',[]):index.setdefault(name,[v['proposed_id']])
                    continue
                if not (v.get('decision')=='hold' and v.get('error') in SCOPE_HOLDS or
                        v.get('decision')=='awaiting licence and identity review' and previous.exists()):continue
                if any(v[x]!=raw[x]for x in ('key','repository','revision_sha','path','rank')):raise ValueError('Changed intake identity')
                backup(site,f)
                backup(site,D/'identity'/f.name)
                old=json.loads(previous.read_bytes())
                if old.get('error') not in SCOPE_HOLDS:raise ValueError('Unexpected intake hold')
                try:
                    if not v.get('proposed_id'):
                        path=D/'scope_review/trees'/v['repository']/(v['revision_sha']+'.json')
                        v=prepare(raw,recovery='notices' if path.exists() else None)
                    cfg=ROOT/'config/part_details'/v['proposed_id']/'working.yaml'
                    backup(site,cfg)
                    if (LIVE/'parts'/v['proposed_id']).exists() or (LIVE/'config/part_details'/v['proposed_id']).exists():
                        raise ValueError('Review existing live design')
                    if 'catalogue_expansion' in read(site/cfg.parent.name/cfg.name):raise ValueError('Review prior approval')
                    reason=assess(dict(v),index,activate=True)
                except Exception as exc:
                    reason=str(exc)[:300] or type(exc).__name__
                    current=receipt(raw)
                    if current.get('decision')=='local analysis':raise
                    put(f,dict(current,decision='hold',error=reason))
                counts[reason or 'local analysis']+=1
                event=dict(rank=raw['rank'],stage='public hardware intake',key=k,previous=old['error'],reason=reason)
                write_log('sources.jsonl',event)
                put(site/'review.json',event)
                print(raw['rank'],k,reason or 'local analysis',flush=True)
    print(counts,flush=True)
if __name__=='__main__':
    with queue_lock(D/'public_review'):run()

