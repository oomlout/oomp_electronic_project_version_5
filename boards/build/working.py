"""Build one board or the catalogue. Git sync requires --commit-in-stages."""
from argparse import ArgumentParser
from datetime import datetime
from concurrent.futures import ProcessPoolExecutor
from contextlib import nullcontext
import re

from boards.definitions.working import definition_path, identifier, read
from project_config import ROOT
from boards.build.monitor import working as monitor


def log(message):
    line = f"[{datetime.now():%H:%M:%S}] {message}"
    monitor.record(line)
    print(line, flush=True)


def build(root, key, *, fetch=False, full=False, assets_only=False, cad_exports=False, force=False):
    if not re.fullmatch(r"oomp_project_github_[a-z0-9_]+", key):
        raise ValueError("Use the complete project folder name")
    path = definition_path(root, key)
    if not path.is_file() or identifier(read(path)) != key:
        raise ValueError(f"Missing or inconsistent board definition: {path}")
    options=dict(fetch=fetch,full=full,assets_only=assets_only,cad_exports=cad_exports,force=force)
    if read(path).get('catalogue_expansion',{}).get('linked_cad'):
        from boards.ingestion.expansion.live_validation import validation_cli
        with validation_cli(read(path.parent/'original/source_manifest.yaml')):
            return _build_project(root,key,path,**options)
    return _build_project(root,key,path,**options)


def _build_project(root,key,path,*,fetch,full,assets_only,cad_exports,force):
    from action_run_normalized_eagle import run_action
    from boards.population.working import populate
    from boards.presentation.working import generate
    log(key)
    if fetch:
        from boards.definitions.download.working import fetch as acquire
        log("    Checking configured GitHub source")
        log("        " + acquire(path))
    board = root / "parts" / key
    if not assets_only:
        log("    Populating board metadata and originals")
        populate(root, root / "parts", records=[read(path)])
        for stage in (("full",) if full else ("convert", "match")):
            log("    Running " + stage)
            run_action(board, stage, force=force)
    if not full and not assets_only and read(path).get("catalogue_expansion",{}).get("linked_cad"):
        from boards.build.linked.working import generate as prepare
        log("    Linked CAD and 2D viewers " + prepare(board,force=force))
    export_changed = False
    if cad_exports or full:
        from boards.cad.exports.working import export
        log("    Exporting KiCad models, checks and views")
        result = export(board, force=force)
        export_changed = result != "current"
        log("        KiCad exports " + result)
    existing = board / "README.md"
    # Harvest pages can contain authored material and independent managed sections.
    # Keep them in place when refreshing match evidence on a local reference build.
    page = existing.read_text(encoding="utf8") if existing.is_file() else ""
    in_place = (not full and "## Component matching" in page
                and ("<!-- square:start -->" in page or "<!-- catalogue-blocks:start -->" in page))
    if not in_place and ((not assets_only and not full) or export_changed):
        log("    Publishing board README and reference sheets")
        run_action(board, "readme")
    from boards.cad.record.working import refresh
    from boards.documentation.working import update
    from kicad_agents.work_queue import queue_lock
    with queue_lock(board/"data_not_in_git", wait=True):
        record = refresh(board, force=force)
        result = generate(board, record, force=force)
        if result == "current":
            from boards.build.catalogue.working import refresh_notes
            refresh_notes(board, record)
        status = result if record["cad"]["status"] == "ready" else record["cad"]["status"]
        if in_place and (board/"oomp_normalized/oomp/matches.json").is_file():
            from boards.build.matches.working import refresh_matches
            refresh_matches(board)
        update(board)
    log("    Reference package " + status)
    return status


def _one(job):
    monitor.check_stop()
    root, key, options = job
    try:
        return key, build(root, key, **options)
    except Exception as error:
        return key, f"{type(error).__name__} {error}"


def build_all(root, *, catalogue_only=False, **options):
    """Use the single-board path so each match is published before its BOM and reference files."""
    definitions = sorted((root / "config/part_details").glob("oomp_project_github_*/working.yaml"))
    if not definitions:
        raise ValueError("No configured board definitions found")
    if not catalogue_only and not options.get("assets_only"):
        from action_sync_component_catalog import matching_index
        from project_config import COMPONENT_PARTS
        log(f"Checking live component records in {COMPONENT_PARTS}")
        index = matching_index()
        log(f"    {len(index['part_ids']):,} parts indexed. Checking saved match inputs for each board.")
    failed = []
    if not catalogue_only:
        # Separate processes keep PDF renderers isolated. Match and conversion
        # retain the single-process component cache and sequential logging.
        parallel = options.get("assets_only") and not options.get("cad_exports") and len(definitions)>3
        jobs = ((root, p.parent.name, options) for p in definitions)
        with (ProcessPoolExecutor(3) if parallel else nullcontext()) as pool:
            results = pool.map(_one, jobs) if pool else map(_one, jobs)
            for number, (key,status) in enumerate(results, 1):
                log(f"[{number}/{len(definitions)}] {key} | {status}")
                if status not in ("current", "ready"):
                    failed.append((key, status))
        log(f"Finished {len(definitions)} boards, {len(failed)} need attention")
        if not options.get("assets_only"):
            from boards.build.render_queue.working import partition
            pending, _ = partition(root / "parts" / p.parent.name for p in definitions)
            log(f"{len(pending)} boards queued for Blender | action_render_queued.bat")
    for key, reason in failed:
        log(f"    {key} | {reason}")
    if any(reason != "missing_outline" for _,reason in failed):
        from boards.build.matches.index.working import generate
        monitor.check_stop()
        generate(root)
        log("Shared publication paused. Repair failed board builds and rerun make.bat all.")
        return 1
    from boards.build.catalogue.working import generate_catalogue
    monitor.check_stop()
    generate_catalogue(root, log)
    if failed:
        log(f"Catalogue finished with {len(failed)} missing board outlines. See report/board_assets.md. Exit code 1.")
    return int(bool(failed))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("board", help="OOMP project ID under config/part_details or all")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--full", action="store_true", help="Run the full pipeline including Blender and KiCad exports")
    modes.add_argument("--skip-render", action="store_true", help="Check conversion, match and refresh documentation without Blender or KiCad exports (default)")
    modes.add_argument("--assets-only", action="store_true", help="Use saved conversion and match data")
    modes.add_argument("--catalogue-only", action="store_true", help="Resume the shared diagrams, navigation, documentation and checks for all boards")
    parser.add_argument("--cad-exports", action="store_true", help="Also export STEP models, checks and KiCad views")
    parser.add_argument("--fetch", action="store_true", help="Retrieve an absent source set from its declared GitHub ref")
    parser.add_argument("--force", action="store_true", help="Rebuild reference files, optional exports and matching")
    parser.add_argument("--commit-in-stages", action="store_true",
                        help="Run action_commit_in_stages.ps1 after make_all, even on errors")
    args = parser.parse_args()
    if args.commit_in_stages and (args.board.lower() != "all" or not args.skip_render):
        parser.error("--commit-in-stages requires all --skip-render")
    if args.skip_render and args.cad_exports:
        parser.error("--skip-render excludes --cad-exports")
    if args.catalogue_only and (args.board.lower()!="all" or args.cad_exports or args.fetch or args.force):
        parser.error("--catalogue-only is for make.bat all with saved board outputs")
    if args.fetch and args.assets_only:
        parser.error("Fetching inputs requires conversion. Omit --assets-only.")
    options = vars(args)
    commit = options.pop("commit_in_stages")
    if options.pop("skip_render"):
        log("Skipping Blender and KiCad exports. Keeping existing renders and refreshing board documentation.")
    key = options.pop("board")
    if key.lower() == "all":
        with monitor.session(ROOT):
            try:
                if commit:
                    from boards.build.commit.working import build_and_sync
                    return build_and_sync(ROOT, lambda: build_all(ROOT, **options), log)
                result = build_all(ROOT, **options)
            except (monitor.StopRequested, KeyboardInterrupt):
                log("Stopped at a safe point. Run watch_make_all.bat to resume.")
                return 130
            log(f"Local build finished with exit code {result}.")
            return result
    options.pop("catalogue_only")
    status = build(ROOT, key, **options)
    return int(status not in ("current", "ready"))


if __name__ == "__main__":
    raise SystemExit(main())
