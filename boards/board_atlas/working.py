"""Run from the project root with python -B -m boards.board_atlas.working."""
import argparse
import json

from .files import CONFIG, INDEX, REPORT, encode, load, publish
from .publish import catalogue, reports
from .survey import inspect, run


def snapshot():
    return json.loads((REPORT/"boards.json").read_bytes())


def refresh(rows, keys):
    entries = {e["id"]: e for e in json.loads(INDEX.read_bytes())["boards"]}
    if set(keys) - entries.keys():
        raise ValueError("Unknown board ID")
    updates = {key: inspect(entries[key])[0] for key in sorted(set(keys))}
    rows = [updates.get(r["id"], r) for r in rows]
    publish(REPORT/"boards.json", encode(rows)+"\n")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("survey", "pilot", "refresh", "publish", "verify"))
    parser.add_argument("ids", nargs="*")
    args = parser.parse_args()
    if bool(args.ids) != (args.action == "refresh"):
        parser.error("Only refresh takes one or more board IDs")
    if args.action == "verify":
        from .verify import verify
        verify(snapshot())
        return
    rows = run() if args.action == "survey" else snapshot()
    if args.action == "pilot":
        from .draw import pilot
        pilot()
        rows = refresh(rows, load(CONFIG/"pilot.yaml"))
    if args.action == "refresh":
        rows = refresh(rows, args.ids)
    reports(rows)
    catalogue(rows)
    print("Published", len(rows), "boards")


if __name__ == "__main__":
    main()
