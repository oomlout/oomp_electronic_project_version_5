"""Verify the navigation and rendered references against the published catalogue."""

import csv
import json
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import cache

from .working import CAT, OUT, ROOT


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
        ET.parse(folder / "oomp_normalized/presentation/module_square.svg")
        check_path(tuple(index["boards"][k][2]))

    with ThreadPoolExecutor(max_workers=10) as pool:
        list(pool.map(check_board, rows))
        list(
            pool.map(check_path, [tuple(path.split("/")) for path in index["designs"]])
        )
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
