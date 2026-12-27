"""Build the square viewer index from saved public catalogue records, without changing CAD or decisions."""

import csv
import json
from concurrent.futures import ThreadPoolExecutor

import yaml

from project_config import COMPONENT_PARTS, PAGES_URL, PROJECT_URL, ROOT

CAT = ROOT / "report/functional_blocks/harvest/catalogue"
OUT = ROOT / "report/functional_blocks/squares"
SAMPLES = ROOT / "report/functional_blocks/proposals/patterns"
FEATURED = ("5fe10d", "9cb623", "178a0c")


def read_board(row):
    code = row["short"]
    raw = (CAT / "web" / f"{code}.js").read_text(encoding="utf8")
    data = json.loads(raw.split("=", 1)[1].strip(" ;\r\n"))
    assert (data["short"], data["id"]) == (code, row["project_id"])
    return data


def read_part(name):
    source = COMPONENT_PARTS / name / "web.yaml"
    if source.is_file():
        data = yaml.load(
            source.read_text(encoding="utf8"),
            Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader),
        )
        path = data["taxonomy"]["path"]
        if "_".join(path) == name:
            return path
    return [name]


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    with (CAT / "reconciliation/boards.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    index, components, lookup = {}, {}, {}
    featured = json.JSONDecoder().raw_decode(
        (SAMPLES / "explorer.html")
        .read_text(encoding="utf8")
        .split("const boards = ", 1)[1]
    )[0]
    with ThreadPoolExecutor(max_workers=10) as pool:
        for row, data in zip(rows, pool.map(read_board, rows)):
            k = row["short"]
            assert k not in index
            index[k] = [
                data["title"],
                row["status"],
                data["pattern"],
                row["wave"] == "pilot",
            ]
            if k in featured:
                assert set(featured[k]["blocks"]) == {b["id"] for b in data["blocks"]}
            for b in data["blocks"]:
                path = b["path"]
                assert path[0] == "functional_block" and len(path) >= 2
                lookup.setdefault("/".join(path), []).append([k, b["id"]])
                for item in b["items"]:
                    if item["match"]:
                        components[item["match"]] = None
        print(
            "Boards",
            len(index),
            "designs",
            len(lookup),
            "components",
            len(components),
            flush=True,
        )
        ids = sorted(components)
        components = dict(zip(ids, pool.map(read_part, ids)))
    print("Missing intermediate paths", sum(len(p) == 1 for p in components.values()))
    payload = dict(
        boards=index,
        parts=components,
        designs=lookup,
        samples=featured,
        repo=PROJECT_URL,
        pages=PAGES_URL,
    )
    output = (
        "window.library="
        + json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace(
            "<", r"\u003c"
        )
        + ";"
    )
    (OUT / "index.js").write_bytes(output.encode())


if __name__ == "__main__":
    main()
