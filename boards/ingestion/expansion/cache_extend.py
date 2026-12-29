"""Look for missing project caches on pinned ancestry. Keep diagnostics separate from approvals."""
from hashlib import sha256
import json,time
from pathlib import PurePosixPath as P
from .inventory import all_rows,receipt,D,put
from .acquire import tree,quote,pinned_bytes
from .cache_history import history
from .cache_search import probe
from .cache_check import diagnostic
from kicad_agents.work_queue import queue_lock


def run():
    site=D/'scope_review'
    for raw in all_rows():
        v=receipt(raw)
        if not v.get('error','').startswith('Missing pinned legacy symbol cache '):continue
        key=v['key']
        saved=site/'history'/(key+'.json')
        checked=site/'validated_history'/saved.name
        if checked.exists():continue
        rev=v['revision_sha']
        repo=v['repository']
        pcb=P(v['path']).with_suffix('.kicad_pcb')
        name=str(pcb.with_name(pcb.stem+'-cache.lib'))
        if v['error'].split(' | ',1)[0]!='Missing pinned legacy symbol cache '+name:raise ValueError('Cache path drift')
        try:
            if not saved.exists():
                sch=str(pcb.with_suffix('.sch'))
                sheet=pinned_bytes(f'https://raw.githubusercontent.com/{repo}/{rev}/'+quote(sch),*tree(raw)[sch],8388608)
                info=dict(pcb=str(pcb),rev=rev,repo=repo,expected=name,schematic_sha256=sha256(sheet).hexdigest())
                past=history(info)
                put(saved,past)
                print(v['rank'],repo,len(past['commits']),[c['same_schematic'] for c in past['copies']],flush=True)
                time.sleep(1)
            else:past=json.loads(saved.read_bytes())
            if (past['path'],past['revision'],past['repo'])!=(name,rev,repo):raise ValueError('Cache ancestry drift')
            if not any(c['same_schematic'] for c in past['copies']):continue
            probe(v)
            result=diagnostic(v)
            put(checked,result)
            print(v['rank'],result.get('error','Review recovered cache'),flush=True)
        except Exception as exc:
            print(v['rank'],key,str(exc)[:155],flush=True)


if __name__=='__main__':
    with queue_lock(D/'cache_history'):run()

