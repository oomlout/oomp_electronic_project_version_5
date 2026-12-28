"""Read every new publication including Markdown destinations and SVG markup."""

import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from xml.etree import ElementTree

from ..files import ROOT
from .working import REGISTRY, board_links, definitions, ident, index


def check():
    data = index()
    registry = json.loads(REGISTRY.read_bytes())
    parts = ROOT / "parts"
    tree = definitions()
    if set(data["categories"]) != set(map(ident, tree)):
        raise ValueError("Missing category")
    files = set()
    targets = set()
    by_key = {r["short"]: k for k, r in data["boards"].items()}
    examples = set()
    for path in tree:
        key = ident(path)
        folder = parts / key
        item = json.loads((folder / "working.yaml").read_bytes())
        if (
            item["id"] != key
            or item["path"] != path.split("/")
            or item["kind"] != path.split("/")[0]
        ):
            raise ValueError(key)
        files.update(
            [
                folder / "README.md",
                folder / "README_AI.md",
                folder / "summary.svg",
                ROOT / "navigation" / path / "README.md",
            ]
        )
        if item["examples"]:
            files.add(folder / "example/README.md")
        count = sum(
            any(k == key or k.startswith(key + "_") for k in b["examples"])
            for b in data["boards"].values()
        )
        if count != item["boards"]:
            raise ValueError(key)
        for x in item["examples"]:
            s = x["board"]
            address = x["path"]
            if (
                address != f"{key}/example/example_{registry[key][s]:04}"
                or data["boards"][by_key[s]]["examples"][key] != address
                or address in examples
            ):
                raise ValueError(address)
            files.update(
                [parts / address / "README.md", parts / address / "summary.svg"]
            )
            examples.add(address)
    if examples != {v for b in data["boards"].values() for v in b["examples"].values()}:
        raise ValueError("Example inventory")

    def read(p):
        if p.suffix == ".svg":
            if not ElementTree.parse(p).getroot().tag.endswith("svg"):
                raise ValueError(p)
            return set()
        body = p.read_text(encoding="utf8")
        if not body.strip():
            raise ValueError(p)
        return {
            type(p)(os.path.normpath(p.parent / target))
            for target in re.findall(r"\]\(([^)]+)\)", body)
            if not target.startswith("https://")
        }

    def board(k):
        body = (parts / k / "README.md").read_text(encoding="utf8")
        if any(line not in body for line in board_links(k) if line):
            raise ValueError("Board links " + k)

    with ThreadPoolExecutor(6) as pool:
        for links in pool.map(read, sorted(files)):
            targets.update(links)
        print(len(files), "files read,", len(targets), "link destinations", flush=True)
        missing = [
            p
            for p, ok in zip(
                sorted(targets - files),
                pool.map(
                    lambda p: p.is_relative_to(ROOT) and p.is_file(),
                    sorted(targets - files),
                ),
            )
            if not ok
        ]
        if missing:
            raise ValueError((len(missing), missing[:6]))
        list(pool.map(board, data["boards"]))
    print(
        "Verified", len(tree), "category pages and", len(examples), "numbered examples"
    )
