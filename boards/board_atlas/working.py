"""Run from the project root with python -B -m boards.board_atlas.working."""

import argparse
import json
from concurrent.futures import ThreadPoolExecutor

from .files import CONFIG, INDEX, REPORT, encode, load, publish
from .publish import catalogue, reports
from .survey import inspect, run, store
from .categories.working import build, enrich


def classified(rows):
    with ThreadPoolExecutor(3) as workers:
        result = [row for row, _ in workers.map(store, map(enrich, rows))]
    publish(REPORT / "boards.json", encode(result) + "\n")
    return result


def snapshot():
    return json.loads((REPORT / "boards.json").read_bytes())


def refresh(rows, keys):
    entries = {e["id"]: e for e in json.loads(INDEX.read_bytes())["boards"]}
    if set(keys) - entries.keys():
        raise ValueError("Unknown board ID")
    updates = {key: inspect(entries[key])[0] for key in sorted(set(keys))}
    rows = [updates.get(r["id"], r) for r in rows]
    publish(REPORT / "boards.json", encode(rows) + "\n")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action",
        choices=("survey", "categories", "pilot", "refresh", "publish", "verify"),
    )
    parser.add_argument("ids", nargs="*")
    args = parser.parse_args()
    if bool(args.ids) != (args.action == "refresh"):
        parser.error("Only refresh takes one or more board IDs")
    if args.action == "verify":
        from .verify import verify
        from .categories.verify import check

        check()
        verify(snapshot())
        return
    if args.action in {"survey", "categories"}:
        build()
    rows = run() if args.action == "survey" else snapshot()
    if args.action in {"categories", "publish"}:
        rows = classified(rows)
    if args.action == "pilot":
        from .draw import pilot

        pilot()
        rows = refresh(rows, load(CONFIG / "pilot.yaml"))
    if args.action == "refresh":
        rows = refresh(rows, args.ids)
    reports(rows)
    catalogue(rows)
    if args.action in {"survey", "categories"}:
        from boards.functional_blocks.squares.readmes import main as update_boards

        update_boards()
    print("Published", len(rows), "boards")


if __name__ == "__main__":
    main()
