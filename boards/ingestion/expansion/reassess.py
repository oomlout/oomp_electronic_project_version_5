"""Recheck explicit project and hardware notices for previously inconclusive source reviews."""
import json
from .inventory import D,ROOT,RECEIPTS,all_rows,receipt,put
from .review import assess,inspect,scope,hardware_scope
from .cycle import write_log
from kicad_agents.work_queue import queue_lock

def run(apply=False,cache=False):
    from .acquire import prepare
    index=json.loads((D/'baseline.json').read_bytes())
    pending=[]
    for row in all_rows():
        v=receipt(row)
        if cache and not v.get('proposed_id') and v.get('error')=='Cache identity conflict':
            pending.append((row,v))
        if not v.get('proposed_id'):continue
        if v.get('decision')=='local analysis' or row['batch']==1:
            history=json.loads((D/'identity'/(v['key']+'.json')).read_bytes())
            if history['board']!=v['proposed_id']:raise ValueError('Identity drift')
            for key in history['identities']:index.setdefault(key,[v['proposed_id']])
        elif not cache and v.get('decision')=='hold' and v.get('error') in ('Review missing or multiple licence signals','Check scope of software licence for board files'):
            pending.append(v)
    if cache:
        for row,previous in pending:
            print(row['rank'],row['repository'],flush=True)
            if not apply:continue
            if previous!=receipt(row):raise ValueError('Changed receipt')
            before=D/'recovery'/row['key']/'before_case.json'
            if not before.exists():put(before,previous)
            try:
                fresh=prepare(row)
            except Exception as failure:
                reason=str(failure)
                put(RECEIPTS/(row['key']+'.json'),dict(row,decision='hold',error=reason))
            else:
                reason=assess(fresh,index,activate=True)
            write_log('sources.jsonl',dict(stage='pinned tree case recheck',key=row['key'],reason=reason))
            print('  ',reason or 'local analysis',flush=True)
        return
    for v in pending:
        path,info,keys,observed=inspect(v)
        def licensed(item):
            text=(path.parent/'original'/item['file']).read_text('utf-8-sig',errors='replace')
            if v['repository'].lower().startswith(('olimex/','electroniccats/')) and 'readme' in item['file'].lower():
                return bool(hardware_scope(v['repository'],text))
            return scope(item,text)=='CC-BY-SA' and 'CC-BY-SA' in item['signals']
        if not any(licensed(x) for x in observed):continue
        print(v['rank'],v['repository'],flush=True)
        if not apply:continue
        target=RECEIPTS/(v['key']+'.json')
        if json.loads(target.read_bytes())!=v or 'catalogue_expansion' in info:
            raise ValueError('Review changed inputs')
        prior=D/'recovery'/v['key']/'before_scope'
        for original in [target,path,D/'identity'/target.name]:
            saved=prior/original.parent.name/original.name
            if not saved.exists():put(saved,original.read_bytes())
        fresh=dict(v,decision='awaiting licence and identity review')
        fresh.pop('error')
        reason=assess(fresh,index,activate=True)
        write_log('sources.jsonl',dict(stage='explicit project licence in readme',key=v['key'],reason=reason))
        print('  ',reason or 'local analysis',flush=True)

if __name__=='__main__':
    import sys
    with queue_lock(D/'acquisition',wait=True):run('--apply' in sys.argv,cache='--case' in sys.argv)

