"""Quarantine retired generated parts after the replacement examples exist."""

import json
from datetime import datetime, timezone

from ...examples.working import CAT, CONFIG, PARTS, ROOT, lookup, require
from ...circuits.working import published
from ..identity import addresses


def read(path):
    return json.loads(path.read_bytes())


def archive():
    circuits = published()
    table = addresses(circuits, verify=True)
    live = {"_".join(c["pattern"][:n]) for c in circuits.values()
            for n in range(1, len(c["pattern"]) + 1)}
    active = {c["pattern_example"] for c in circuits.values()}
    require(len(active) == len(circuits), "Duplicate active example")
    source = {"_".join(c["source_pattern"][:n]) for c in circuits.values()
              for n in range(1, len(c["source_pattern"]) + 1)}
    source.update(read(CAT / "superseded.json"))
    source.update(name.split("/")[0] for name in table)
    old = {p for p in PARTS.glob("board_pattern*") if p.is_dir()
           and p.name not in live and p.name in source}
    former = read(CONFIG / "retired_block_examples.json")
    obsolete = {path.split("/")[0] for path in former}
    obsolete.add("functional_block_lighting_addressable")
    old.update(PARTS / name for name in obsolete if (PARTS / name).is_dir())
    for p in old:
        record = read(p / "working.yaml")
        require(record["id"] == p.name and record["kind"] in ("pattern", "board_pattern", "family"), p)
    for address in set(table.values()) - active:
        folder = PARTS / address
        if folder.parents[1] not in old and folder.is_dir():
            row = read(folder / "working.yaml")
            require(row.get("kind") == "board_pattern_example" and row["address"] == address, folder)
            old.add(folder)
    if not old:
        print("Pattern parts are current")
        return
    for k, circuit in circuits.items():
        dest = PARTS / circuit["pattern_example"]
        require(read(dest / "working.yaml")["board"] == k and (dest / "README.md").is_file(), k)
    for name in former.values():
        require(read(PARTS / lookup()[name] / "working.yaml")["legacy_id"] == name, name)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    dest = ROOT / "data_not_in_git/pattern_archive" / stamp
    require(dest.resolve().is_relative_to(ROOT) and not dest.exists(), dest)
    paths = []
    for p in sorted(old):
        require(p.resolve() == p and p.resolve().is_relative_to(PARTS.resolve()), p)
        paths.append(p.relative_to(PARTS).as_posix())
    dest.mkdir(parents=True)
    (dest / "manifest.json").write_text(json.dumps(paths, indent=2), encoding="utf8")
    for name in paths:
        target = dest / name
        target.parent.mkdir(exist_ok=True, parents=True)
        (PARTS / name).rename(target)
    print(f"Archived {len(paths)} retired folders in {dest}")


if __name__ == "__main__":
    archive()
