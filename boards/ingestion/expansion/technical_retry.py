"""Re-stage previously blocked projects only when a pinned technical probe passes."""
import json
from collections import Counter
from boards.ingestion.proposals.working import auxiliary_placeholder
from kicad_agents.work_queue import queue_lock


def eligible(raw,scan,trial):
    if (scan.get('key')!=raw['key'] or scan.get('rev')!=raw['revision_sha']
            or scan.get('repo')!=raw['repository']):return {}
    if scan.get('reason')=='unresolved library table' and scan['files'] and all(
            entry['blob']==entry['received'] for entry in scan['files']):
        return {entry['path']:entry['sha256'] for entry in scan['files']}
    if (scan.get('reason')=='external library table' and len(scan['files'])==1
            and scan['files'][0]['blob']==scan['files'][0]['received']):
        return {scan['files'][0]['path']:scan['files'][0]['sha256']}
    if scan.get('reason')=='empty file' and len(scan['files'])==1:
        f=scan['files'][0]
        if (auxiliary_placeholder(f['path']) and f['size']==0 and f['blob']==f['received']
                and f['blob']=='e69de29bb2d1d6434b8b29ae775ad8c2e48c5391'):
            return {f['path']:f['sha256']}
    if (scan.get('header')=='EESchema Schematic File Version 5' and not scan['subsheet']
            and trial.get('key')==raw['key'] and trial.get('revision')==raw['revision_sha']
            and trial.get('result',{}).get('connected_pins') and not trial.get('error')):
        return trial['files']
    return {}


def run():
    from .inventory import D,LIVE,ROOT,RECEIPTS,all_rows,receipt,put
    from .review import assess
    from .cycle import write_log
    from .acquire import prepare
    from .public_intake import backup
    index=json.loads((D/'baseline.json').read_bytes())
    counts=Counter()
    for f in (D/'identity').glob('*.json'):
        prior=json.loads(f.read_bytes())
        if not prior.get('reason'):
            for item in prior['identities']:index.setdefault(item,[prior['board']])
    for raw in all_rows():
        k=raw['key']
        scan=D/'technical_holds'/(k+'.json')
        if not scan.is_file():continue
        trial=D/'technical_trials'/scan.name
        report=json.loads(scan.read_bytes())
        expected=eligible(raw,report,json.loads(trial.read_bytes()) if trial.exists() else {})
        if not expected:continue
        v=receipt(raw)
        site=D/'recovery'/k/'technical'
        if v.get('decision')=='local analysis' or (site/'review.json').exists():continue
        if not (v.get('decision')=='hold' and not v.get('proposed_id') and v['error']==report['error']
                or (site/'acquired'/scan.name).is_file() and v.get('decision')=='awaiting licence and identity review'):continue
        if any(v[x]!=raw[x] for x in ('key','revision_sha','repository','path','rank')):raise ValueError('Identity drift')
        f=RECEIPTS/scan.name
        backup(site,f)
        backup(site,D/'identity'/scan.name)
        try:
            fresh=prepare(raw,recovery='embedded' if report['reason'] in ('external library table','unresolved library table') else None)
            packet=json.loads((D/'packets'/scan.name).read_bytes())
            hashes={s['path']:s['sha256'] for s in packet['source_files']}
            if not expected.items()<=hashes.items():raise ValueError('Probe and packet differ')
            board=fresh['proposed_id']
            if (LIVE/'parts'/board).exists() or (LIVE/'config/part_details'/board).exists():raise ValueError('Existing live board')
            backup(site,ROOT/'config/part_details'/board/'working.yaml')
            reason=assess(fresh,index,activate=True)
        except Exception as exc:
            reason=str(exc)[:300] or type(exc).__name__
            current=receipt(raw)
            if current.get('decision')=='local analysis':raise
            put(f,dict(current,decision='hold',error=reason))
        counts[reason or 'local analysis']+=1
        entry=dict(stage='technical retry',rank=raw['rank'],key=k,previous=report['error'],reason=reason)
        write_log('sources.jsonl',entry)
        put(site/'review.json',entry)
        print(raw['rank'],k,reason or 'local analysis',flush=True)
    print(counts,flush=True)


if __name__=='__main__':
    with queue_lock(D/'acquisition',wait=True):run()

