"""Extract CAD evidence and build reference assets without committing or pushing."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import traceback
import json
from project_config import ROOT
from kicad_agents.work_queue import queue_lock


def build(job):
    board, extract_only, force, *options = job
    cad_exports = bool(options and options[0])
    try:
        from boards.cad.record.working import refresh
        if cad_exports:
            from boards.cad.exports.working import export
            from boards.cad.working import evidence
            from action_run_normalized_eagle import run_action
            if evidence(board)[0].is_file() and export(board, force=force) != "current":
                run_action(board, "readme")
        with queue_lock(board/"data_not_in_git", wait=True):
            record = refresh(board, force)
            cad = record["cad"]
            status = cad["status"]
            if not extract_only:
                from boards.presentation.working import generate
                from boards.documentation.working import update
                result = generate(board, record, force)
                if status == "ready":
                    status = result
                if status in ("ready", "current", "missing_outline"):
                    update(board)
        return dict(board=board.name,status=status,pins=len(cad.get("pins",[])),
                    components=len(cad.get("components",[])),reason=cad.get("reason",""))
    except Exception:
        return dict(board=board.name,status="error",reason=traceback.format_exc())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board",nargs="?",default="all")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--extract-only",action="store_true")
    mode.add_argument("--cad-exports",action="store_true",help="Also export STEP, checks and KiCad images")
    parser.add_argument("--force",action="store_true")
    parser.add_argument("--jobs",type=int,default=3)
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("Choose at least one job")
    selected = [ROOT/"parts"/p.parent.name for p in sorted((ROOT/"config/part_details").glob("*/working.yaml"))
                if args.board in ("all",p.parent.name)]
    if not selected:
        parser.error("No matching board definitions")
    results=[]
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        for i,row in enumerate(pool.map(build,[(b,args.extract_only,args.force,args.cad_exports) for b in selected]),1):
            results.append(row)
            print(f"[{i}/{len(selected)}] {row['status']} {row['board']} {row['reason']}", flush=True)
    directory = ROOT/"build/board_assets"
    if args.board != "all":
        directory = directory/args.board
    report = directory/("extract.json" if args.extract_only else "assets.json")
    report.parent.mkdir(exist_ok=True,parents=True)
    report.write_text(json.dumps(results,indent=2),encoding="utf-8")
    print(report)
    return int(any(r["status"] not in ("current","ready") for r in results))


if __name__ == "__main__":
    raise SystemExit(main())
