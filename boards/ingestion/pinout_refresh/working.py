"""Refresh published connector guides from saved CAD, without running a CAD build."""
from argparse import ArgumentParser
from collections import Counter
import csv
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import yaml

from boards.definitions.sources.working import checksum
from boards.definitions.working import definition_path, read
from boards.ingestion.audit.pinouts.working import check_rows
from boards.ingestion.publish.working import ROOT, STATE, candidates, completed, verified_input
from kicad_agents.work_queue import queue_lock


VERSION = "OOMP pinout 3"
LOG = STATE / "pinout_refresh.jsonl"
KEY = re.compile(r"oomp_project_github_[a-z0-9_]+")


def eligible(parts, acquired, ready):
    """Never race a live or failed ingestion. Include previously archived publications."""
    for board in sorted(parts.glob("oomp_project_github_*")):
        if board.name in acquired and ready.get(board.name) != acquired[board.name]:
            continue
        if (board / "oomp_normalized/presentation/images/pinout.pdf").is_file():
            yield board.name


def verify_table(data, media):
    with (media / "pinout.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    issues = check_rows(data, rows)
    if issues:
        raise ValueError("Pin table disagrees with saved CAD: " + issues[0])
    return len(rows)


def check_stage(media, stage, pins, holes):
    """Reject an incomplete package or any change to pin order or part selection."""
    import pymupdf
    from PIL import Image

    for name in ("pinout.csv", "bom.csv"):
        if checksum(stage / name) != checksum(media / name):
            raise ValueError("Changed table " + name)
    count = max(1, (pins + 17) // 18)
    first = 1 + max(1, (holes + 16) // 17)
    with pymupdf.open(stage / "images/pinout.pdf") as guide, pymupdf.open(stage / "contact_sheet.pdf") as book:
        if guide.metadata.get("keywords") != VERSION:
            raise ValueError("Unexpected pinout layout version")
        if guide.is_repaired or book.is_repaired or len(guide) != count or len(book) != first + count:
            raise ValueError("Wrong number of pinout or combined pages")
        for i, page in enumerate(guide):
            if page.rect != pymupdf.Rect(0, 0, 842, 595):
                raise ValueError(f"Unexpected guide size on page {i+1}")
            content = page.get_text()
            if not content.strip() or content != book[first+i].get_text():
                raise ValueError(f"Combined PDF disagrees on guide page {i+1}")
    for name in ("images/pinout.png", "previews/pinout.webp", "survey.png", "previews/survey.webp"):
        with Image.open(stage / name) as image:
            image.load()
            lo, hi = image.convert("L").getextrema()
            if min(image.size) < 100 or lo == hi:
                raise ValueError("Empty preview " + name)
    return count


def refresh(key, commit):
    """Use the saved definition verbatim, including its existing generated CAD block."""
    import pymupdf
    from boards.presentation.working import build_files, fingerprint
    from boards.presentation.publication.working import publish
    from boards.verification.working import inspect_board, verify_pdfs

    if not KEY.fullmatch(key):
        raise ValueError("Invalid board ID")
    board = ROOT / "parts" / key
    norm = board / "oomp_normalized"
    media = norm / "presentation"
    cache = board / "data_not_in_git"
    if not (media / "images/pinout.pdf").is_file():
        raise ValueError("No saved guide")
    with queue_lock(cache):
        path = verified_input(key, commit)[0] if commit else definition_path(ROOT, key)
        row = inspect_board(path)  # checks definition identity, original/converted hashes and all managed assets
        if row["status"] != "ready":
            raise ValueError("No ready CAD")
        if not row["pins"]:
            return dict(status="no_pins", pins=0)
        data = yaml.load(path.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        pins = verify_table(data, media)
        words = read(board / "working.yaml").get("bip_39_3_word_space", "")
        signature = fingerprint(path, words, media)
        previous = json.loads((norm / "generated_reference.json").read_bytes())
        if previous.get("signature") == signature:
            with pymupdf.open(media / "images/pinout.pdf") as guide:
                if guide.metadata.get("keywords") == VERSION:
                    verify_pdfs(row)
                    return dict(status="current", pins=pins, pages=len(guide))
        title = data.get("title") or data.get("project_board_name") or data["project_file_basename"]
        info = dict(data, id=key, title=title, words=words)
        fixed = [path, path.parent / "original/source_manifest.yaml", board / "working.yaml",
                 norm / "oomp/matches.json", norm / data["cad"]["pcb"], media / "pinout.csv", media / "bom.csv"]
        hashes = {p: checksum(p) for p in fixed}
        with TemporaryDirectory(dir=cache) as tmp:
            stage = Path(tmp)
            build_files(info, media, stage)
            pages = check_stage(media, stage, pins, len(data["cad"]["holes"]))
            if any(not (stage / name).is_file() for name in previous["files"]):
                raise ValueError("Rebuild would remove existing managed assets")
            if any(checksum(p) != h for p,h in hashes.items()):
                raise RuntimeError("Source, table or CAD changed during backfill")
            publish(board, stage, info, signature)
        verify_pdfs(inspect_board(path))
        if any(checksum(p) != h for p,h in hashes.items()):
            raise RuntimeError("Unexpected change to saved board evidence")
        return dict(status="updated", pins=pins, pages=pages, signature=signature,
                    pinout_sha256=checksum(media / "images/pinout.pdf"))


def log(key, status, **details):
    entry = dict(time=datetime.now(timezone.utc).isoformat(), pid=os.getpid(), id=key,
                 status=status, **details)
    with LOG.open("a",encoding="utf8") as stream:
        print(json.dumps(entry), file=stream)
    print(entry["time"], key, status, details.get("error", ""), flush=True)


def main():
    parser = ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--only", action="append", help="One published ID, repeatable")
    selection.add_argument("--all", action="store_true", help="Snapshot all previously published boards")
    args = parser.parse_args()
    done = Counter()
    with queue_lock(STATE / "pinout_worker"):
        acquired, ready = dict(candidates()), completed()
        keys = list(dict.fromkeys(args.only)) if args.only else list(eligible(ROOT / "parts", acquired, ready))
        print(f"Checking {len(keys)} published pinouts", flush=True)
        for key in keys:
            if (STATE / "stop_pinout_refresh").exists():
                print("Stopping between boards", flush=True)
                return 2
            try:
                commit = acquired.get(key)
                if commit and ready.get(key) != commit:
                    raise ValueError("Board is still in the ingestion queue")
                log(key, "checking", commit=commit)
                result = refresh(key, commit)
            except Exception as exc:
                result = dict(status="error", error=f"{type(exc).__name__}: {exc}")
            log(key, **result)
            done[result["status"]] += 1
    print(json.dumps(done), flush=True)
    return int(bool(done["error"]))


if __name__ == "__main__":
    raise SystemExit(main())
