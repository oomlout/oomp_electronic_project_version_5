"""Single-writer expansion driver. Build reviewed sources only, never publish or render."""
from collections import Counter
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime, timezone
from hashlib import md5
import argparse
import json
import shutil
import time
import traceback

from project_config import ROOT
from kicad_agents.work_queue import queue_lock
from boards.definitions.working import read
from boards.definitions.sources.working import checksum
from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.sources.working import verify

D=ROOT/"expansion"
INDEX=D/"ledger.json"


def event(v, status, **fields):
    record=dict(key=v["key"], title=v["project"], status=status, utc=datetime.now(timezone.utc).isoformat(),
                id=v.get("proposed_id"),batch=v.get("batch"),**fields)
    with (D/"events.jsonl").open("a",encoding="utf8") as f:
        print(json.dumps(record),file=f)
    ledger=json.loads(INDEX.read_bytes()) if INDEX.exists() else {}
    ledger[v["key"]]=record
    put(INDEX,ledger)
    errors=[x for x in ledger.values() if x['status'] in ('error','hold','partial') or x.get('issues')]
    put(D/'failures.json',errors)
    recovery=D/'reports/hold_recovery.json'
    queued={r['key'] for r in json.loads(recovery.read_bytes())['boards'] if r['status']=='reopened'} if recovery.is_file() else set()
    def display(r):
        return 'reopened' if r['status']=='hold' and r.get('stage')!='eligibility' and r['key'] in queued else r['status']
    counts=Counter(display(r) for r in ledger.values())
    lines=['# Expansion progress','',str(record['utc']),f'',' · '.join(f'{n} {s}' for s,n in counts.items()),
           '',f'Free disk space {shutil.disk_usage(ROOT).free/2**30:.1f} GiB','',
           '','[Hold recovery including reopened boards](reports/hold_recovery.md) · [Checks and ranked missing parts](reports/README.md) · [Open cases](failures.json) · [Supervisor guide](../boards/ingestion/expansion/README.md)','','| Batch | Board | Last checkpoint | Seconds |','|---|---|---|---|']
    for r in ledger.values():
        lines.append(f'| {r["batch"]} | [{r["title"]}](logs/{r["key"]}.txt) | {display(r)} | {r.get("seconds","")} |')
    put(D/'README.md',"\n".join(lines)+"\n")
    print(record["utc"],v["key"],status,fields.get("error",""),flush=True)
    from .sync import trigger
    from .inventory import LIVE
    sync_status=trigger(LIVE,D,ledger.values())
    if sync_status not in ("below threshold","already synced"):
        print("Staged sync",sync_status,flush=True)


def process(v,resume_cad=False):
    from boards.build.working import build
    from boards.verification.working import inspect_board,verify_pdfs
    from mcp_server.generate.working import build as generate,build_schematic
    from mcp_server.schematic.verification.working import audit
    from mcp_server.verification.working import verify as verify_layers
    from boards.functional_blocks.catalogue.intake.working import inspect
    from boards.functional_blocks.catalogue.partition.working import partition
    k=v["proposed_id"]
    board=ROOT/"parts"/k
    n=board/"oomp_normalized"
    path=ROOT/"config/part_details"/k/"working.yaml"
    definition=read(path)
    source=path.parent/"original"
    manifest=read(source/"source_manifest.yaml")
    if (manifest['upstream_commit']!=v["revision_sha"] or definition["catalogue_expansion"]["key"]!=v["key"]
        or definition['project_github_url'].lower()!="https://github.com/"+v['repository'].lower()):
        raise ValueError('Packet and definition disagree')
    verify(source,manifest)
    draft=D/'profile_drafts'/(v['key']+'.json')
    profile=path.parent/'functional_blocks.yaml'
    if not profile.exists() and draft.is_file():
        from boards.definitions.working import save
        reviewed=json.loads(draft.read_bytes())
        if (v.get('decision')!='local analysis' or reviewed['key']!=v['key'] or
            reviewed['id']!=k or reviewed['revision']!=manifest['upstream_commit']):
            raise ValueError('Review profile identity')
        save(profile,reviewed['spec'])
    event(v,"building")
    if resume_cad:
        from action_run_normalized_eagle import conversion_inputs,conversion_is_current
        if not conversion_is_current(board,conversion_inputs(board)):raise ValueError('Converted CAD inputs changed')
        if json.loads((n/'oomp/validation.json').read_bytes())['status']!='passed':raise ValueError('Invalid linked CAD')
        validation=json.loads((n/'oomp/matches.json').read_bytes())
        if checksum(n/'original_converted/working.kicad_pcb')!=validation['pcb_sha256']:raise ValueError('Stale PCB')
        result='current'
    else:
        result=build(ROOT,k)
    if result not in ("current","ready"):
        raise ValueError("Reference status "+result)
    row=inspect_board(path)
    if row['status']!='ready':raise ValueError('Board assets not ready')
    verify_pdfs(row)
    event(v,"MCP")
    layers=generate((k,['all'],False))
    if layers['status']!='ok':
        raise ValueError(layers['error'])
    _,views,empty,_=verify_layers(k,['all'])
    sheets=build_schematic((k,False))
    if sheets['status']!='ok' or audit(k) is None:
        raise ValueError("Schematic check "+str(sheets))
    event(v,"partition")
    short=md5(k.encode(),usedforsecurity=False).hexdigest()[:6]
    r=dict(project_id=k,owner=definition["project_github_user"],title=v['project'],short=short,
           wave="Next",batch="N%03d"%v["batch"],source=manifest['format'],routing_hints="",survey_tags="")
    doc=partition(r,inspect(r),{})
    put(D/"proposals"/(v["key"]+".json"),doc)
    counts=json.loads((n/"presentation/part_counts.json").read_bytes())
    models=json.loads((n/"oomp/model_references.json").read_bytes())
    if not json.loads((board/"data_not_in_git/published_sha256.json").read_bytes()).get("render_pending"):
        raise ValueError("Missing render request")
    return dict(short=short,reference=row,views=len(views),empty=list(empty),components=counts,models=models['counts'],
                terminals=doc['terminal_count'],issues=doc['issues'],blocks=len(doc['blocks']))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch',type=int,default=1)
    parser.add_argument('--only',nargs='+')
    args=parser.parse_args()
    snapshot=json.loads((D/'snapshot.json').read_bytes())
    if checksum(ROOT/'plan.json')!=snapshot['sha256']:
        raise ValueError('Intake plan changed')
    plan=json.loads((ROOT/'plan.json').read_bytes())
    (D/'logs').mkdir(exist_ok=True,parents=True)
    with queue_lock(D):
        for v in plan['queue']:
            if v['batch']!=args.batch or (args.only and v['key'] not in args.only):
                continue
            receipt=D/'acquired'/(v['key']+'.json')
            if receipt.exists():
                v=json.loads(receipt.read_bytes())
                if v.get('decision')!='local analysis':
                    event(v,"hold",error=v.get('error',v.get('decision','pending review')))
                    continue
            if not v.get('proposed_id'):
                event(v,"pending source review")
                continue
            t=time.monotonic()
            event(v,'verify')
            with (D/'logs'/(v["key"]+'.txt')).open('a',encoding='utf8',buffering=1) as log:
                try:
                    with redirect_stdout(log),redirect_stderr(log):
                        evidence=process(v)
                    event(v,'review',seconds=round(time.monotonic()-t,2),**evidence)
                except Exception as exc:
                    traceback.print_exc(file=log)
                    event(v,'error',seconds=round(time.monotonic()-t,2),error=str(exc)[:700])


if __name__=='__main__':
    main()

