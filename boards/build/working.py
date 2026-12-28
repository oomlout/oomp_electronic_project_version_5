"""Build one board or all configured boards locally. No commits or pushes."""
from argparse import ArgumentParser
from datetime import datetime
import re

from boards.definitions.working import definition_path, identifier, read
from project_config import ROOT


def log(message):
    print(f"[{datetime.now():%H:%M:%S}] {message}", flush=True)


def build(root, key, *, fetch=False, full=False, assets_only=False, cad_exports=False, force=False):
    from action_run_normalized_eagle import run_action
    from boards.population.working import populate
    from boards.presentation.working import generate

    if not re.fullmatch(r"oomp_project_github_[a-z0-9_]+", key):
        raise ValueError("Use the complete project folder name")
    path = definition_path(root, key)
    if not path.is_file() or identifier(read(path)) != key:
        raise ValueError(f"Missing or inconsistent board definition: {path}")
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
    in_place = (not full and not assets_only and "## Component matching" in page
                and "<!-- square:start -->" in page)
    if not in_place and ((not assets_only and not full) or export_changed):
        log("    Publishing board README and reference sheets")
        run_action(board, "readme")
    from boards.cad.record.working import refresh
    from boards.documentation.working import update
    from kicad_agents.work_queue import queue_lock
    with queue_lock(board/"data_not_in_git", wait=True):
        record = refresh(board, force=force)
        result = generate(board, record, force=force)
        status = result if record["cad"]["status"] == "ready" else record["cad"]["status"]
        if in_place:
            from boards.build.matches.working import refresh_matches
            refresh_matches(board)
        update(board)
    log("    Reference package " + status)
    return status


def build_all(root, **options):
    """Use the single-board path so each match is published before its BOM and reference files."""
    definitions = sorted((root / "config/part_details").glob("oomp_project_github_*/working.yaml"))
    if not definitions:
        raise ValueError("No configured board definitions found")
    if not options.get("assets_only"):
        from action_sync_component_catalog import matching_index
        from project_config import COMPONENT_PARTS
        log(f"Checking live component records in {COMPONENT_PARTS}")
        index = matching_index()
        log(f"    {len(index['part_ids']):,} parts indexed. Checking saved match inputs for each board.")
    failed = []
    for number, definition in enumerate(definitions, 1):
        key = definition.parent.name
        log(f"[{number}/{len(definitions)}] {key}")
        try:
            status = build(root, key, **options)
            if status not in ("current", "ready"):
                failed.append((key, status))
        except Exception as error:
            log(f"    Failed {type(error).__name__} {error}")
            failed.append((key, str(error)))
    log(f"Finished {len(definitions)} boards, {len(failed)} need attention")
    for key, reason in failed:
        log(f"    {key} | {reason}")
    return int(bool(failed))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("board", help="OOMP project ID under config/part_details or all")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--full", action="store_true", help="Run the full pipeline including Blender and KiCad exports")
    modes.add_argument("--assets-only", action="store_true", help="Use saved conversion and match data")
    parser.add_argument("--cad-exports", action="store_true", help="Also export STEP models, checks and KiCad views")
    parser.add_argument("--fetch", action="store_true", help="Retrieve an absent source set from its declared GitHub ref")
    parser.add_argument("--force", action="store_true", help="Rebuild reference files, optional exports and matching")
    args = parser.parse_args()
    if args.fetch and args.assets_only:
        parser.error("Fetching inputs requires conversion. Omit --assets-only.")
    options = vars(args)
    key = options.pop("board")
    if key.lower() == "all":
        return build_all(ROOT, **options)
    status = build(ROOT, key, **options)
    return int(status not in ("current", "ready"))


if __name__ == "__main__":
    raise SystemExit(main())
