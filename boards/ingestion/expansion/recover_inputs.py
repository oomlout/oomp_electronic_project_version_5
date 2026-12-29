"""Reassess explicitly selected intake failures after deeper pinned evidence review."""
import argparse,json
from .inventory import D,RECEIPTS,all_rows,put,receipt,read,ROOT
from .acquire import prepare
from .review import inspect,assess
from .scope_bank import find
from .cycle import write_log
from kicad_agents.work_queue import queue_lock

def recover(ranks):
    rows=all_rows()
    index=json.loads((D/'baseline.json').read_bytes())
    for f in (D/'identity').glob('*.json'):
        record=json.loads(f.read_bytes())
        if record.get('reason'):continue
        for name in record['identities']:index.setdefault(name,[record['board']])
    for rank in ranks:
        if not 1<=rank<=len(rows):raise ValueError('Invalid rank')
        raw=rows[rank-1]
        k=raw['key']
        target=RECEIPTS/(k+'.json')
        backup=D/'recovery'/k/'missing_inputs'/target.name
        original=json.loads((backup if backup.exists() else target).read_bytes())
        if original.get('proposed_id') or original['decision']!='hold' or any(original.get(n)!=raw[n] for n in ('key','revision_sha','repository','path')):
            raise ValueError('Hold changed')
        def current():return receipt(raw)
        if current().get('decision')=='local analysis':
            print(rank,'Already reopened',flush=True)
            continue
        if original['error']=='No upstream notices in design ancestry' and raw['repository'].startswith('freetronics/'):
            mode='notices'
        elif original['error'].startswith(('HTTP Error 404','Missing pinned legacy symbol cache')):
            mode='historical'
            record=json.loads((D/'scope_review/validated_history'/target.name).read_bytes())
            if not record.get('comparison') and not record.get('diagnostic_only'):raise ValueError('No comparison')
        else:raise ValueError('Wrong recovery type')
        if not backup.exists():put(backup,target.read_bytes())
        if current()!=original and current().get('decision')!='awaiting licence and identity review':
            print(rank,'Prior review',current().get('error'),flush=True)
            continue
        try:
            fresh=prepare(raw,recovery=mode)
            path,info,keys,observed=inspect(fresh)
            folder=path.parent/'original'
            manifest=read(folder/'source_manifest.yaml')
            evidence=find(fresh['repository'],folder,manifest,observed)
            if mode=='notices' and not evidence:raise ValueError('No positive hardware scope')
            if mode=='historical' and manifest.get('historical_cache')!=record['evidence']:
                raise ValueError('Historical evidence changed')
            if 'catalogue_expansion' in info or current()!=fresh:raise ValueError('Receipt or authorship changed')
            reason=assess(fresh,index,activate=True)
            write_log('sources.jsonl',dict(stage='missing input review',key=k,reason=reason,
                       evidence=evidence,cache=manifest.get('historical_cache')))
            print(rank,k,reason or 'local analysis',(evidence or {}).get('licence',''),flush=True)
        except Exception as exc:
            if current().get('decision')=='awaiting licence and identity review':
                put(target,dict(current(),decision='hold',error=str(exc)))
            write_log('sources.jsonl',dict(stage='missing input review',key=k,reason=str(exc)))
            print(rank,'Review',str(exc)[:145],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('ranks',type=int,nargs='+')
    args=p.parse_args()
    with queue_lock(D/'acquisition',wait=True):
        recover(args.ranks)

