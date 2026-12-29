"""Complete an explicitly reviewed handoff only after independent live regeneration."""
from pathlib import Path
import json,subprocess,sys
from .inventory import all_rows,receipt,D,ROOT,LIVE,put
from .cycle import status,clock,signature,write_log
from .handoff import assert_idle,code
from .working import event
from boards.definitions.sources.working import checksum
from kicad_agents.work_queue import queue_lock


def compare(row,v,old,checked):
    file=D/'proof'/(row['key']+'.json')
    saved=json.loads(file.read_bytes())
    if (old.get('id')!=row['id'] or v['key']!=row['key'] or v['revision_sha']!=row['revision']
            or old['status'] not in ('verified locally','complete') or old.get('issues')
            or checked['id']!=row['id'] or checked['short']!=row['short'] or checked['key']!=row['key']
            or saved['check']!=checked['check'] or checked['check']['issues']
            or checksum(file)!=row['proof'] or saved['files']!=signature(v)):
        raise ValueError('Live verification differs from reviewed proof '+row['key'])
    for rel in ('config/part_details/'+row['id']+'/functional_blocks.yaml',
                'config/part_details/'+row['id']+'/original/source_manifest.yaml'):
        if checksum(LIVE/rel)!=saved['files'][rel]:raise ValueError('Changed input '+rel)
    for name in ('matches','validation','manifest','analysis','readme'):
        if not checked[name]:raise ValueError('No evidence '+name)


def accept(reviewed):
    root=D/'maintenance'
    directory=root/'registrations'/checksum(reviewed)
    decision=json.loads(reviewed.read_bytes())
    if (json.loads((directory/'request.json').read_bytes())!=decision or
        json.loads((directory/'pending_live_validation.json').read_bytes())['boards']!=decision['boards'] or
        json.loads((directory/'transaction/verified.json').read_bytes())['manifest']!=checksum(directory/'transaction/changes.json')):
        raise ValueError('Review handoff journal')
    assert_idle(LIVE)
    if code(ROOT,LIVE,json.loads((root/'sources.json').read_bytes())):
        raise ValueError('Reconcile code before accepting')
    evidence=subprocess.run([sys.executable,'-B','-m','boards.ingestion.expansion.live_validation'],
        input=reviewed.read_bytes(),stdout=subprocess.PIPE,cwd=LIVE,check=True)
    results=json.loads(evidence.stdout.splitlines()[-1])
    inventory=all_rows()
    if len(results)!=len(decision['boards']) or len(results)!=len(decision['ranks']):
        raise ValueError('Incomplete result')
    records=[]
    for rank,row,checked in zip(decision['ranks'],decision['boards'],results):
        v=receipt(inventory[rank-1])
        old=status(v)
        compare(row,v,old,checked)
        records.append((v,old))
    assert_idle(LIVE)
    put(directory/'verified_live.json',dict(utc=clock(),results=results))
    for v,old in records:
        if old['status']=='complete':continue
        fields={k:value for k,value in old.items() if k not in ('status','key','title','id','batch','utc')}
        event(v,'complete',**fields,integrated=True,verified=True,registration=directory.name)
    from .coverage import collect
    collect()
    write_log('batch_events.jsonl',dict(stage='verified live',ranks=decision['ranks'],registration=directory.name))


if __name__=='__main__':
    with queue_lock(D/'maintenance'),queue_lock(D,wait=True):
        accept(Path(sys.argv[1]))

