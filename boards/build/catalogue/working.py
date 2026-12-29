"""Local post-processing for make all. Run publishers only on reconciled evidence."""

import csv
import json
import subprocess
import sys
import time


def refresh_notes(board, record):
    from boards.presentation.publication.working import END, START, write_notes

    norm = board / "oomp_normalized"
    manifest = json.loads((norm / "generated_reference.json").read_bytes())
    for name in ("README.md", "README_AI.md"):
        file = board / name
        if file.exists():
            old = file.read_text(encoding="utf8")
            if old.count(START) != old.count(END) or old.count(START) > 1:
                raise ValueError(f"Incomplete reference section in {file}")
    title = (
        record.get("title")
        or record.get("project_board_name")
        or record["project_file_basename"]
    )
    write_notes(board, dict(record, id=board.name, title=title), manifest["files"])


def inventory(root):
    folder = root / "report/functional_blocks/harvest/catalogue/reconciliation"
    with (folder / "boards.csv").open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    live = {
        p.parent.name
        for p in (root / "config/part_details").glob(
            "oomp_project_github_*/working.yaml"
        )
    }
    saved = {r["project_id"] for r in rows}
    if (
        not live
        or live != saved
        or len(rows) != len(saved)
        or len({r["short"] for r in rows}) != len(rows)
    ):
        raise ValueError(
            f"Reconcile the functional catalogue before building. Missing or extra boards {sorted(live ^ saved)[:5]}"
        )
    return rows


def generate_catalogue(root, log):
    from boards.board_atlas.files import publish

    from .stages import pipeline

    if any((root / 'config/part_details').glob('oomp_project_github_*/functional_blocks.yaml')):
        from boards.build.expansion.working import refresh
        from project_config import ROOT
        if root.resolve() != ROOT.resolve():
            raise ValueError('Run the catalogue build in its own checkout')
        refresh()
    rows = inventory(root)
    total = time.monotonic()
    timings = []
    from boards.build.monitor.working import check_stop
    for name, action in pipeline(root, rows):
        check_stop()
        log("Catalogue | " + name)
        start = time.monotonic()
        if isinstance(action, tuple):
            subprocess.run(
                [sys.executable, "-B", "-u", "-m", *action], cwd=root, check=True
            )
        else:
            action()
        elapsed = round(time.monotonic() - start, 1)
        timings.append({"stage": name, "seconds": elapsed})
        log(f"    Finished {name} in {elapsed:.1f}s")
    publish(
        root / "build/board_assets/catalogue_timings.json",
        json.dumps(timings, indent=2) + "\n",
    )
    log(
        f"Catalogue finished for {len(rows):,} boards in {time.monotonic() - total:.1f}s"
    )
