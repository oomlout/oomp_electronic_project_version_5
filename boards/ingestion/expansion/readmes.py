"""Update marked module sections only, with a recoverable prior proof."""
from hashlib import sha256
import json
from .inventory import ROOT,D,put
from .cycle import clock,signature,write_log,status
from .checks import board_readme,check_module_links
from kicad_agents.work_queue import queue_lock


def refresh(proof):
    key=proof.stem
    old=json.loads(proof.read_bytes())
    board=ROOT/'parts'/old['check']['board']
    v=dict(proposed_id=board.name,key=key)
    if status(v)['status'] not in ('verified locally','partial'):return False
    readme=board/'README.md'
    n=board/'oomp_normalized/analysis'
    doc=json.loads((n/'functional_blocks.yaml').read_bytes())
    items=json.loads((n/'classifications.json').read_bytes())
    content=board_readme(board,doc,items).encode()
    name=readme.relative_to(ROOT).as_posix()
    prior=old['files'][name]
    digest=sha256(content).hexdigest()
    if prior==digest:
        if content!=readme.read_bytes():raise ValueError('Review README changes '+key)
        return False
    archive=D/'amendments'/key/prior
    proposed=dict(old['files'],**{name:digest})
    current=signature(v)
    if current==old['files']:
        put(archive/'proof.json',proof.read_bytes())
        put(archive/'README.md',readme.read_bytes())
        put(archive/'replacement.md',content)
    elif (current!=proposed or not (archive/'proof.json').is_file()
          or (archive/'proof.json').read_bytes()!=proof.read_bytes()
          or (archive/'replacement.md').read_bytes()!=content):
        raise ValueError('Review manual changes '+key)
    if sha256((archive/'README.md').read_bytes()).hexdigest()!=prior:
        raise ValueError('Archived README mismatch')
    put(readme,content)
    if signature(v)!=proposed or board_readme(board,doc,items).encode()!=content:
        raise ValueError('Review output drift '+key)
    put(proof,dict(old,files=proposed,readme_updated=clock()))
    write_log('batch_events.jsonl',dict(stage='readme',key=key,before=prior,after=digest))
    return True


if __name__=='__main__':
    with queue_lock(D,wait=True):
        print(sum(refresh(p) for p in sorted((D/'proof').glob('*.json'))),'updated')

