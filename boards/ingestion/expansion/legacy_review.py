"""Recheck early pair holds against the current legacy importer and the pinned tree."""
import json
from pathlib import PurePosixPath as P


def eligible(v,files):
    if (v.get('decision')!='hold' or v.get('proposed_id') or
            v.get('error') not in ('Review alternate basenames, legacy sheets or missing CAD pair',
                                   'Review legacy hierarchy or unsupported sheet version')):
        return False
    path=P(v['path'])
    if v['error'].startswith('Review legacy') and str(path.with_name(path.stem+'-cache.lib')) not in files:
        return False
    return path.suffix=='.kicad_pcb' and all(str(path.with_suffix(s)) in files
            for s in ['.kicad_pcb','.sch','.pro']) and str(path.with_suffix('.kicad_sch')) not in files


def run(apply=False):
    from .inventory import D,RECEIPTS,leads,receipt,put
    from .acquire import prepare
    from .review import assess
    from .cycle import write_log
    from kicad_agents.work_queue import queue_lock
    with queue_lock(D/'acquisition'):
        rows=leads()
        index=json.loads((D/'baseline.json').read_bytes())
        pending=[]
        for raw in rows:
            v=receipt(raw)
            if v.get('proposed_id') and (v.get('decision')=='local analysis' or raw['batch']==1):
                record=json.loads((D/'identity'/(v['key']+'.json')).read_bytes())
                if record['board']!=v['proposed_id']:raise ValueError('Board identity drift')
                for key in record['identities']:index.setdefault(key,[v['proposed_id']])
                continue
            if not v.get('error','').startswith(('Review alternate','Review legacy hierarchy')):continue
            if (D/'recovery'/(v['key']+'-v2-check.json')).exists():continue
            path=D/'trees'/raw['repository']/(raw['revision_sha']+'.json')
            if not path.exists():continue
            data=json.loads(path.read_bytes())
            if (data['repo']!=raw['repository'] or data['commit']!=raw['revision_sha']
                or any(raw[k]!=v[k] for k in ('key','path','revision_sha','repository'))):
                raise ValueError('Tree identity drift')
            if eligible(v,data['files']):pending.append((raw,v))
        print('Exact legacy pairs',len(pending),flush=True)
        if not apply:return
        for raw,old in pending:
            key=raw['key']
            archive=D/'recovery'/(key+'-v2.json')
            if archive.exists() and json.loads(archive.read_bytes())!=old:raise ValueError('Prior hold changed')
            put(archive,old)
            try:
                new=prepare(raw)
                assess(new,index,activate=True)
            except Exception as exc:
                held=receipt(raw)
                put(RECEIPTS/(key+'.json'),dict(held,decision='hold',error=str(exc)))
            v=receipt(raw)
            write_log('sources.jsonl',dict(key=key,stage='legacy pair review',decision=v['decision'],error=v.get('error')))
            put(D/'recovery'/(key+'-v2-check.json'),v)
            print(raw['rank'],v.get('error') or v['decision'],flush=True)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--apply',action='store_true')
    run(p.parse_args().apply)

