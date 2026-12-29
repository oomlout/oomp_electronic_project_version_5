"""Stable per-pattern board addresses. Source spelling is kept separately."""

from collections import Counter
import re
from ..examples.working import CONFIG, MAKERS, read_json, require, encode, write
from ..common.working import read
from .classification.working import membership, facets

REGISTRY = CONFIG / "pattern_example_numbers.json"


def technical(path):
    path = list(path)
    require(path and path[0] == "board_pattern", path)
    if path[-1] in MAKERS:
        path.pop()
    require(
        MAKERS.isdisjoint(path) and all(re.fullmatch("[a-z0-9_]+", p) for p in path),
        path,
    )
    return path


def addresses(circuits, verify=False):
    prior = read_json(REGISTRY) if REGISTRY.is_file() else {}
    table = dict(prior)
    last = Counter()
    for key, dest in table.items():
        family, _, code = key.partition("/")
        require(
            re.fullmatch("board_pattern(?:_[a-z0-9_]+)?", family)
            and re.fullmatch("[0-9a-f]{6}", code),
            key,
        )
        require(re.fullmatch(family + "/example/example_[0-9]{4,}", dest), dest)
        last[family] = max(last[family], int(dest.rsplit("_", 1)[1]))
    overrides = read(CONFIG / "pilot_pattern_assignments.yaml")
    assigned = membership()
    require(assigned.keys() == circuits.keys() or verify and circuits.keys() <= assigned.keys(),
            ("Review pattern membership", sorted(assigned.keys() ^ circuits.keys())[:8]))
    for k, c in sorted(circuits.items()):
        path = c.get("source_pattern", c["pattern"])
        if not path:
            c["assignment_basis"] = overrides[k]["evidence"]
            path = overrides[k]["path"]
        c["source_pattern"] = path
        c["pattern"] = technical(assigned[k])
        require(c["pattern"] == assigned[k], k)
        c["pattern_facets"] = facets(technical(path))
        family = "_".join(c["pattern"])
        key = family + "/" + k
        if key not in table:
            last[family] += 1
            table[key] = family + f"/example/example_{last[family]:04d}"
        c["pattern_example"] = table[key]
    require(len(set(table.values())) == len(table), "Pattern example collision")
    write(REGISTRY, encode(table), verify)
    return table
