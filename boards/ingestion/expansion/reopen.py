"""Reopen only selected, hash-checked hardware records for local analysis."""
from .inventory import D,ROOT,LIVE,RECEIPTS,all_rows,receipt,read,put
from .cycle import write_log
from .review import inspect,assess
from .scope_bank import find
from kicad_agents.work_queue import queue_lock
import json

def run(ranks,apply=False):
    rows=all_rows()
    index=json.loads((D/'baseline.json').read_bytes())
    for f in (D/'identity').glob('*.json'):
        record=json.loads(f.read_bytes())
        if record.get('reason'):continue
        for name in record['identities']:index.setdefault(name,[record['board']])
    for i in ranks:
        v=receipt(rows[i-1])
        k=v['key']
        if v.get('decision')!='hold' or v.get('error') not in ('Review missing or multiple licence signals',
                'Check scope of software licence for board files','Licence restrictions need review'):
            print(i,'Skip unrelated decision',flush=True)
            continue
        path,info,keys,observed=inspect(v)
        folder=path.parent/'original'
        evidence=find(v['repository'],folder,read(folder/'source_manifest.yaml'),observed)
        if not evidence:
            print(i,'No scoped evidence',flush=True)
            continue
        if any(name in index for name in keys) or 'catalogue_expansion' in info or (LIVE/'parts'/path.parent.name).exists():
            print(i,'Review possible duplicate',flush=True)
            continue
        print(i,k,evidence['licence'],evidence['source'],evidence['line'],flush=True)
        if not apply:continue
        target=RECEIPTS/(k+'.json')
        prev=D/'recovery'/k/'scope_bank'
        if json.loads(target.read_bytes())!=v:raise ValueError('Changed hold')
        for a in [path,target,D/'identity'/target.name]:
            b=prev/a.parent.name/a.name
            if not b.exists():put(b,a.read_bytes())
            if b.read_bytes()!=a.read_bytes():raise ValueError('Prior recovery differs')
        fresh=dict(v,decision='awaiting licence and identity review')
        fresh.pop('error')
        reason=assess(fresh,index,activate=True)
        write_log('sources.jsonl',dict(stage='pinned hardware scope',key=k,reason=reason,evidence=evidence))
        if reason:print(i,'Held',reason,flush=True)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('ranks',nargs='+',type=int)
    p.add_argument('--apply',action='store_true')
    args=p.parse_args()
    with queue_lock(D/'acquisition',wait=True):
        run(args.ranks,args.apply)

