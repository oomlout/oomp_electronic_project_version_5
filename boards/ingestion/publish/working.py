"""Build verified imports in one process, reusing the read-only component catalogue."""
from argparse import ArgumentParser
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime,timezone
import json
import shutil
import sys
import time
import traceback

from boards.build.working import build
from boards.definitions.working import definition_path, read, identifier
from boards.ingestion.sources.working import STATE, verify
from boards.ingestion.status.working import events
from boards.verification.working import inspect_board,verify_pdfs
from kicad_agents.work_queue import queue_lock
from project_config import ROOT


def event(key,status,**data):
    row = dict(time=datetime.now(timezone.utc).isoformat(),id=key,status=status,**data)
    line = json.dumps(row,ensure_ascii=False)
    with (STATE/"builds.jsonl").open("a",encoding="utf8") as f:
        print(line,file=f)
    print(line,flush=True)


def candidates():
    path = STATE/"source_intake.jsonl"
    if not path.is_file():
        return []
    found = {}
    with path.open(encoding="utf8") as f:
        for line in f:
            if not line.endswith("\n"):
                continue
            row = json.loads(line)
            if row["status"]=="acquired":
                found[row["id"]] = row["commit"]
    return found.items()


def completed(full=False):
    revisions, finished = {}, {}
    for row in events(STATE/"builds.jsonl"):
        key = row["id"]
        if row["status"]=="building":
            revisions[key] = row["commit"]
            finished.pop(key,None)
        elif row["status"]=="error":
            finished.pop(key,None)
        elif row["status"]=="assets_checked" and row.get("cad")=="ready" and key in revisions:
            if full and not (row.get("full_requested") and row.get("studio")
                             and row.get("exports") and row.get("checks")):
                finished.pop(key,None)
                continue
            finished[key] = revisions[key]
    return finished


def verified_input(key,commit):
    path = definition_path(ROOT,key)
    record = read(path)
    original = path.parent/"original"
    manifest = read(original/"source_manifest.yaml")
    if identifier(record)!=key or manifest.get("upstream_commit")!=commit:
        raise ValueError("Source receipt and board identity differ")
    if set(record["source"]["files"])!={e["path"] for e in manifest["files"]}:
        raise ValueError("Source manifest and definition differ")
    verify(original,manifest)
    return path,record


def can_resume(key,commit):
    """Recheck a completed reference pass on disk without launching KiCad or Blender."""
    from mcp_server.verification.working import verify as verify_layers
    from mcp_server.schematic.verification.working import audit
    path,record = verified_input(key,commit)
    for folder in ("parts_source","parts"):
        published = read(ROOT/folder/key/"working.yaml")
        if any(k not in published or published[k]!=v for k,v in record.items()):
            return False
    row = inspect_board(path)
    if row["status"]!="ready" or row["matches"]!="current":
        return False
    verify_pdfs(row)
    verify_layers(key,["all"])
    sheets = audit(key)
    return sheets is not None or (record.get("project_legacy_kicad_sources") and
        "working.kicad_sch" not in record["source"]["files"]) or not any(
        f.lower().endswith((".sch",".kicad_sch")) for f in record["source"]["files"])


def build_one(key,commit,full=False,*,resume_exports=False):
    from mcp_server.generate.working import build as generate, build_schematic
    from mcp_server.verification.working import verify as verify_layers
    from mcp_server.schematic.verification.working import audit
    from mcp_server.storage.working import board_dir
    normalized = board_dir(key)
    path,record = verified_input(key,commit)
    event(key,"building",full=full,commit=commit)
    if full and resume_exports:
        print("Verified production and studio outputs. Resuming KiCad exports.",flush=True)
        build(ROOT,key,assets_only=True,cad_exports=True)
    else:
        build(ROOT,key,full=full)
    row = inspect_board(path)
    verify_pdfs(row)
    event(key,"reference_checked",report=row)
    result = generate((key,["all"],False))
    if result["status"]!="ok":
        raise RuntimeError(result["error"])
    _,layers,empty,_ = verify_layers(key,["all"])
    event(key,"layers_checked",layers=len(layers),blank=list(empty))
    sheets = build_schematic((key,False))
    if sheets["status"]=="error":
        raise RuntimeError(sheets["error"])
    if (sheets["status"]=="missing" and record.get("project_legacy_kicad_sources")
            and "working.kicad_sch" not in record["source"]["files"]):
        sheets["status"]="legacy_unconverted"
    if sheets["status"]=="missing" and any(s.endswith((".sch",".kicad_sch")) for s in record["source"]["files"]):
        raise ValueError("Original schematic exists but there is no normalized schematic")
    if sheets["status"]=="ok" and audit(key) is None:
        raise ValueError("Schematic verification found no published sheet")
    from boards.ingestion.audit.working import component_counts, full_outputs
    details = (full_outputs(normalized, sheets["status"]=="ok") if full
               else component_counts(normalized/"presentation"))
    event(key,"assets_checked",cad=row["status"],schematic=sheets["status"],
          pages=sheets.get("sheets",0),full_requested=full,**details,
          studio=(normalized/"presentation/images/pcb_studio.png").is_file(),
          exports=(normalized/"generated_exports.json").is_file())


def main():
    p = ArgumentParser(description=__doc__)
    order = p.add_mutually_exclusive_group()
    order.add_argument("--only",action="append",help="Only these acquired IDs, in order")
    order.add_argument("--first",action="append",default=[],help="Check these acquired IDs first, then continue the queue")
    order.add_argument("--rebuild-first",action="append",default=[],help="Run these IDs through the stage checks before resuming the queue, even with a prior receipt")
    p.add_argument("--exclude",action="append",default=[])
    p.add_argument("--follow",action="store_true")
    p.add_argument("--full",action="store_true")
    p.add_argument("--resume",action="store_true",help="Recheck completed boards at the requested build level")
    p.add_argument("--reserve-gib",type=int,default=0,
                   help="Stop before starting a board if less than this many GiB remain on the project drive")
    args = p.parse_args()
    if args.reserve_gib < 0:
        p.error("--reserve-gib must be nonnegative")
    if args.rebuild_first:
        args.first = args.rebuild_first
    if args.first or (args.only and not args.follow):
        missing = set(args.first or args.only).difference(dict(candidates()))
        if missing:
            p.error("No acquired source receipt for " + ", ".join(sorted(missing)))
    stream = sys.stderr
    seen = set()
    errors = 0
    logs = STATE/"board_logs"
    logs.mkdir(parents=True,exist_ok=True)
    with queue_lock(STATE/"build_worker"):
        prior = completed(full=args.full) if args.resume else {}
        for key in args.rebuild_first:
            prior.pop(key,None)
        while not (STATE/"stop_builds").exists():
            ready = dict(candidates())
            for key in args.only or [*args.first, *ready]:
                if key in seen or key in args.exclude or key not in ready:
                    continue
                if (STATE/"stop_builds").exists():
                    break
                if not key.startswith("oomp_project_github_") or not key.replace("_","").isalnum():
                    raise ValueError("Unexpected source receipt ID")
                seen.add(key)
                with (logs/(key+".log")).open("a",encoding="utf8",buffering=1) as log:
                    try:
                        with redirect_stdout(log),redirect_stderr(log):
                            if prior.get(key)==ready[key]:
                                try:
                                    from boards.ingestion.publish.resume.working import full_current
                                    if can_resume(key,ready[key]) and (not args.full or full_current(ROOT/"parts"/key)):
                                        print(f"{datetime.now(timezone.utc).isoformat()} Verified saved board, resuming queue")
                                        continue
                                except Exception as exc:
                                    print(f"Recheck failed, running normal guarded build: {exc}")
                            if args.reserve_gib:
                                free = shutil.disk_usage(ROOT).free
                                if free < args.reserve_gib * 2**30:
                                    message = (f"Stopped before {key}, {free/2**30:.2f} GiB free, "
                                               f"requested reserve {args.reserve_gib} GiB")
                                    print(message, flush=True)
                                    print(message, file=stream, flush=True)
                                    return 3
                            resume_exports = False
                            if args.resume and args.full and key not in args.rebuild_first:
                                from boards.ingestion.publish.resume.working import ready_for_exports
                                board = ROOT/"parts"/key
                                if (board/"oomp_normalized/presentation/images/pcb_studio.png").is_file():
                                    try:
                                        _, record = verified_input(key,ready[key])
                                        resume_exports = ready_for_exports(board,record)
                                    except (OSError,KeyError,TypeError,ValueError) as exc:
                                        print(f"Could not validate export checkpoint: {exc}")
                            if resume_exports:
                                build_one(key,ready[key],True,resume_exports=True)
                            else:
                                build_one(key,ready[key],args.full)
                    except Exception as exc:
                        traceback.print_exc(file=log)
                        event(key,"error",error=str(exc))
                        errors += 1
            if not args.follow or (args.only and set(args.only).issubset(seen.union(args.exclude))):
                break
            time.sleep(15)
    return int(bool(errors))


if __name__=="__main__":
    raise SystemExit(main())
