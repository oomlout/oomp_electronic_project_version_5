"""Build the four linked part families from reconciled board analyses."""

import csv
import json
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

from boards.functional_blocks.circuits.working import load_analysis

from ..files import CONFIG, REPORT, ROOT, encode, load, publish
from .collect import collect
from .graphics import COLORS, preview
from .pages import category, example, ident

BLOCKS = ROOT / "report/functional_blocks"
REGISTRY = CONFIG / "example_numbers.json"
INDEX = REPORT / "categories.json"


def definitions():
    tree = {
        path: {"name": name, "definition": definition}
        for path, (name, definition) in load(CONFIG / "categories.yaml").items()
    }
    for role in load(BLOCKS / "proposals/component_roles/starter_roles.yaml")["roles"]:
        parent = max(
            (p for p in tree if role["id"].startswith(ident(p) + "_")), key=len
        )
        path = parent + "/" + role["id"][len(ident(parent)) + 1 :]
        tree[path] = {
            "name": role["name"],
            "definition": role["purpose"],
            "check": role["check"],
            "exclude": role["exclude"],
        }
    if len(set(map(ident, tree))) != len(tree):
        raise ValueError("Ambiguous ID")
    for p in tree:
        if "/" in p and p.rsplit("/", 1)[0] not in tree:
            raise ValueError(p)
    return tree


def allocate(registry, observations):
    for path, shorts in sorted(observations.items()):
        group = registry.setdefault(ident(path), {})
        if len(set(group.values())) != len(group):
            raise ValueError(path)
        start = max(group.values(), default=0) + 1
        for i, k in enumerate(sorted(set(shorts) - group.keys()), start):
            group[k] = i
    return registry


def build():
    tree = definitions()
    with (BLOCKS / "harvest/catalogue/reconciliation/boards.csv").open(
        encoding="utf-8-sig"
    ) as f:
        rows = list(csv.DictReader(f))
    sq = json.loads(
        (BLOCKS / "squares/index.js").read_bytes().split(b"=", 1)[1].rstrip(b";\r\n")
    )
    if set(sq["circuits"]) != {r["short"] for r in rows}:
        raise ValueError("Board inventory mismatch")
    blocks = defaultdict(dict)
    for path, occurrences in sq["designs"].items():
        for k, bid in occurrences:
            blocks[k][bid] = sq["examples"][path]
    desc = defaultdict(set)
    children = defaultdict(list)
    for path in tree:
        if "/" in path:
            children[path.rsplit("/", 1)[0]].append(path)
    info = {}
    bykey = {row["short"]: row for row in rows}

    def scan(d):
        k = d["short"]
        circuit = sq["circuits"][k]
        if d["project_id"] != bykey[k]["project_id"] or {
            b["id"] for b in d["blocks"]
        } != set(blocks[k]):
            raise ValueError(k)
        items = collect(d, circuit, sq["boards"][k][0])
        for p in items:
            if p not in tree or children[p]:
                raise ValueError(p)
            pieces = p.split("/")
            for i in range(len(pieces)):
                desc["/".join(pieces[: i + 1])].add(k)
        info[k] = items

    with ThreadPoolExecutor(3) as pool:
        for d in pool.map(load_analysis, rows):
            scan(d)
    if set(info) != set(bykey):
        raise ValueError("Incomplete scan")
    registry = allocate(
        load(REGISTRY) if REGISTRY.exists() else {},
        {p: desc[p] for p in tree if not children[p]},
    )
    publish(REGISTRY, json.dumps(registry, indent=2, sort_keys=True) + "\n")
    catalogue = {}
    examples = defaultdict(list)
    priority = ["d42e21", "a1aca7", "c0e8d2", "1452b7", "5fe10d", "a43969"]
    for k in sorted(
        info, key=lambda x: (priority.index(x) if x in priority else 100, x)
    ):
        r = bykey[k]
        c = sq["circuits"][k]
        addresses = {}
        for path, items in sorted(info[k].items()):
            key = ident(path)
            address = f"{key}/example/example_{registry[key][k]:04}"
            addresses[key] = address
            examples[path].append(
                (
                    sq["boards"][k][0],
                    k,
                    address,
                    list(dict.fromkeys(x["ref"] for x in items if x["ref"])),
                )
            )
        catalogue[r["project_id"]] = {
            "short": k,
            "analysis_sha256": r["analysis_sha256"],
            "examples": addresses,
            "board_pattern": [c["pattern_example"].split("/")[0]],
            "block_part_id": sorted({a.split("/")[0] for a in blocks[k].values()}),
        }
    print("Classified", len(info), sum(map(len, examples.values())), flush=True)
    art = {}

    def render(d):
        k = d["short"]
        c = sq["circuits"][k]
        for path, items in info[k].items():
            address = catalogue[d["project_id"]]["examples"][ident(path)]
            svg = example(
                tree,
                path,
                d,
                sq["boards"][k][0],
                items,
                address,
                blocks[k],
                c["pattern_example"],
            )
            if examples[path][0][1] == k:
                art[path] = svg

    def render_row(row):
        render(load_analysis(row))

    with ThreadPoolExecutor(5) as pool:
        for i, _ in enumerate(pool.map(render_row, rows), 1):
            if i % 200 == 0:
                print(i, "boards illustrated", flush=True)
    totals = {p: len(desc[p]) for p in tree}
    for p in tree:
        art[p] = category(tree, p, children[p], totals, examples[p], art.get(p))
    preview(
        [art[p] for p in tree if p.startswith("component_role/") and not children[p]],
        "component_roles.png",
    )
    preview(
        [
            art["component_role/" + p]
            for p in (
                "power_supply/input_bypass_capacitor",
                "power_supply/output_bypass_capacitor",
                "indicator/led",
                "indicator/current_limiting_resistor",
            )
        ],
        "role_examples.png",
    )
    preview(
        [
            art[p]
            for p in [
                "interface/digital/i2c",
                "connector_standard/i2c/qwiic",
                "form_factor/arduino/uno",
                "component_role/power_supply/input_bypass_capacitor",
                "interface",
                "component_role",
            ]
        ]
    )
    publish(
        INDEX,
        encode(
            {
                "categories": {
                    ident(p): dict(**v, path=p, boards=totals[p])
                    for p, v in tree.items()
                },
                "boards": catalogue,
            }
        )
        + "\n",
    )
    index.cache_clear()
    print(len(tree), "categories", {p: totals[p] for p in COLORS}, flush=True)


@lru_cache(maxsize=1)
def index():
    return json.loads(INDEX.read_bytes())


def enrich(row):
    entry = index()["boards"][row["id"]]
    row.setdefault(
        "orientation",
        [
            x
            for x in row["form_factor"]
            if x in ("Landscape", "Portrait", "Near square bounds")
        ],
    )
    for name in COLORS:
        row[name] = sorted(k for k in entry["examples"] if k.startswith(name + "_"))
    for name in ("board_pattern", "block_part_id"):
        row[name] = entry[name]
    return row


def board_links(board):
    if not INDEX.is_file():
        return []
    data = index()
    entry = data["boards"].get(board, {})
    lines = []
    for root in COLORS:
        links = [
            f"[{data['categories'][k]['name']}](../{address}/README.md)"
            for k, address in entry.get("examples", {}).items()
            if k.startswith(root + "_")
        ]
        if links:
            lines.append(
                f"| [{data['categories'][root]['name']}](../{root}/README.md) | "
                + " · ".join(links)
                + " |"
            )
    return (
        ["| Browse | Evidence on this board |", "|---|---|", *lines, ""]
        if lines
        else []
    )
