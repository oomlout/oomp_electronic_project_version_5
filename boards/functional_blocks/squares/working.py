"""Build the square viewer index from saved public catalogue records, without changing CAD or decisions."""

import csv
import json
from concurrent.futures import ThreadPoolExecutor

import yaml

from project_config import COMPONENT_PARTS, PAGES_URL, PROJECT_URL, ROOT
from ..circuits.working import load_analysis, project, published
from ..examples.working import canonical, lookup as registry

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
    index, components, lookup, circuits = {}, {}, {}, {}
    featured = json.JSONDecoder().raw_decode(
        (SAMPLES / "explorer.html")
        .read_text(encoding="utf8")
        .split("const boards = ", 1)[1]
    )[0]
    with ThreadPoolExecutor(max_workers=10) as pool:

        def read(row):
            web = read_board(row)
            return web, project(load_analysis(row), web)

        for row, (data, circuit) in zip(rows, pool.map(read, rows)):
            k = row["short"]
            circuits[k] = circuit
            assert k not in index
            index[k] = [
                data["title"],
                row["status"],
                circuit["pattern"],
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
    from ..patterns.identity import addresses

    addresses(circuits)
    for k, c in circuits.items():
        index[k][2] = c["pattern"]
    payload = dict(
        boards=index,
        parts=components,
        designs=lookup,
        renamed={path: canonical(path.split("/")) for path in lookup
                 if not path.startswith("/".join(canonical(path.split("/"))) + "/")},
        examples={path: registry()[path.replace("/", "_")] for path in lookup},
        circuits=circuits,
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
    path = OUT / "index.js"
    if not path.exists() or path.read_bytes() != output.encode():
        path.write_bytes(output.encode())
    published.cache_clear()


if __name__ == "__main__":
    main()
