"""Prepare routing and optional individual KiCad images without publishing to Git."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import sys

from mcp_server.storage.working import ROOT, board_dir, encode, save
from mcp_server.routing.working import routing


def build_schematic(job):
    from mcp_server.schematic.working import cli, load
    identifier, force = job
    try:
        base = board_dir(identifier)
        if cli.directory(base) is None:
            return dict(id=identifier,status="missing",error="No normalized schematic")
        report,_ = load(base,pdf=True,force=force)
        return dict(id=identifier,status="ok",**report["counts"],warnings=report["warnings"])
    except Exception as exc:
        return dict(id=identifier,status="error",error=f"{type(exc).__name__}: {exc}")


def build(job):
    identifier, layers, force = job
    try:
        base = board_dir(identifier)
        report, _ = routing(base, details=True, force=force)
        if layers:
            from mcp_server.images.working import prepare
            prepare(base, report, layers, force=force)
        return dict(id=identifier, status="ok", **report["summary"])
    except Exception as exc:
        return dict(id=identifier, status="error", error=f"{type(exc).__name__}: {exc}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", nargs="?", default="all")
    parser.add_argument("--layers", default="all", help="all, copper, or comma-separated layer names")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--routing-only", action="store_true")
    mode.add_argument("--schematics-only", action="store_true",help="Only export schematic netlists and vector sheets")
    mode.add_argument("--with-schematics", action="store_true",help="Also export schematic netlists and sheets")
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.jobs <= 12:
        parser.error("Choose 1 to 12 workers")
    if args.board != "all":
        board_dir(args.board)
    keys = sorted(p.parent.name for p in (ROOT/"config/part_details").glob("*/working.yaml")
                  if args.board in ("all",p.parent.name))
    if not keys:
        parser.error("No matching definitions")
    rows = []
    layers = [] if args.routing_only else args.layers.split(",")
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        if not args.schematics_only:
            for i, row in enumerate(pool.map(build, ((key,layers,args.force) for key in keys)),1):
                print(f"[{i}/{len(keys)}] {row['status']} {row['id']} {row.get('error','')}",flush=True)
                rows.append(row)
            save(ROOT/"build/mcp"/(args.board+".json"),encode(rows))
        if args.schematics_only or args.with_schematics:
            sheets = []
            for i,row in enumerate(pool.map(build_schematic, ((key,args.force) for key in keys)),1):
                print(f"[{i}/{len(keys)}] schematic {row['status']} {row['id']} {row.get('error','')}",flush=True)
                sheets.append(row)
            save(ROOT/"build/mcp"/(args.board+".schematics.json"),encode(sheets))
            rows.extend(sheets)
    from mcp_server.catalog.working import refresh
    refresh()
    return int(any(r["status"]=="error" for r in rows))


if __name__ == "__main__":
    sys.exit(main())
