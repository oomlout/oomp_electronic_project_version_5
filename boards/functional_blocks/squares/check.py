"""Verify the navigation and rendered references against the published catalogue."""

import csv
import json
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import cache

from .working import CAT, OUT, ROOT
from ..examples.working import canonical, lookup


@cache
def check_path(path):
    if path:
        check_path(path[:-1])
        target = ROOT / "navigation" / "/".join(path) / "README.md"
        if not target.is_file():
            raise FileNotFoundError(target)


def main():
    index = json.loads(
        (OUT / "index.js").read_text(encoding="utf8").split("=", 1)[1][:-1]
    )
    with (CAT / "reconciliation/boards.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert set(index["boards"]) == {row["short"] for row in rows}
    expected = Counter()
    for path, examples in index["designs"].items():
        for k, b in examples:
            expected[k] += 1

    def check_board(row):
        k = row["short"]
        folder = ROOT / "parts" / row["project_id"]
        data = (folder / "README.md").read_text(encoding="utf8")
        assert (
            data.count("<!-- square:start -->")
            == data.count("<!-- square:end -->")
            == 1
        ), k
        region = data.split("<!-- square:start -->")[1].split("<!-- square:end -->")[0]
        assert region.count("&block=") == expected[k], k
        circuit = index["circuits"][k]
        address = circuit["pattern_example"]
        assert address.split("/")[0] == "_".join(circuit["pattern"])
        assert address in region
        record = json.loads((ROOT / "parts" / address / "working.yaml").read_bytes())
        assert (record["board"], record["project"]) == (k, row["project_id"])
        assert Counter(
            b for group in circuit["groups"] for b in group["ids"]
        ) == Counter(circuit["names"].keys()), k
        for group in circuit["groups"]:
            check_path(tuple(group["path"]))
        for entries in circuit["connectors"].values():
            for item in entries:
                check_path(tuple(item["path"]))
                check_path(tuple(item["path"][:2] + item["path"][3:]))
        svg = ET.parse(folder / "oomp_normalized/presentation/module_square.svg")
        text = set(svg.getroot().itertext())
        assert {"oomp_electronic_project", "PROJECT"} <= text
        check_path(tuple(index["boards"][k][2]))

    with ThreadPoolExecutor(max_workers=10) as pool:
        list(pool.map(check_board, rows))

        def check_example(key):
            path = key.split("/")
            check_path(canonical(path))
            dest = lookup()["_".join(path)]
            assert dest == index["examples"][key]
            assert (ROOT / "parts" / dest / "README.md").is_file(), dest

        list(pool.map(check_example, index["designs"]))
    print(
        len(rows),
        "boards",
        sum(expected.values()),
        "blocks",
        len(index["designs"]),
        "designs",
    )


if __name__ == "__main__":
    main()
