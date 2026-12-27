"""Audit saved MCP assets against the current designs without regenerating them."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
import json

from PIL import Image
from mcp_server.images.working import RECIPE as PIXELS, select
from mcp_server.routing.working import RECIPE as ROUTES
from mcp_server.storage.working import ROOT, assets, board_dir, checked, design, digest, read_json, save

DEFAULT = "F.Cu,B.Cu,F.Silkscreen,B.Silkscreen,Edge.Cuts"


def verify(key, required):
    base = board_dir(key)
    folder = assets(base)
    pcb = design(base)
    pro = checked(pcb.parent, "working.kicad_pro")
    eagle = checked(base, "original", "working.brd")
    source = digest(pcb.read_bytes())
    size = 0

    def raw(name, expected):
        nonlocal size
        data = checked(folder, name).read_bytes()
        if digest(data) != expected:
            raise ValueError(f"Unexpected contents of {name}")
        size += len(data)
        return data

    manifest = checked(folder, "routing_manifest.json")
    routes = read_json(manifest, {})
    if (routes.get("recipe") != ROUTES or routes.get("pcb_sha256") != source or
            routes.get("source") != pcb.relative_to(base).as_posix() or
            routes.get("eagle_sha256") != (digest(eagle.read_bytes()) if eagle.exists() else None)):
        raise ValueError("Missing or stale routing data")
    report = json.loads(raw("routing.json", routes["files"]["routing.json"]))
    raw("features.json.gz", routes["files"]["features.json.gz"])
    if report["board_id"] != key or report["pcb_sha256"] != source:
        raise ValueError("Wrong board in routing report")
    size += manifest.stat().st_size
    counts, empty = Counter(), Counter()
    if required:
        path = checked(folder, "layers.json")
        plots = read_json(path, {})
        if (plots.get("recipe") != PIXELS or plots.get("pcb_sha256") != source or
                plots.get("project_sha256") != (digest(pro.read_bytes()) if pro.exists() else None)):
            raise ValueError("Missing or stale layer images")
        size += path.stat().st_size
        missing = set(select(report, required)) - plots["layers"].keys()
        if missing:
            raise ValueError("Missing " + ", ".join(sorted(missing)))
        for layer, info in plots["layers"].items():
            name = f"layers/{layer}.png"
            if name != info["path"] or plots["files"][name] != info["sha256"] or select(report,[layer]) != [layer]:
                raise ValueError(f"Inconsistent layer entry {layer}")
            with Image.open(BytesIO(raw(name, info["sha256"])), formats=["PNG"]) as image:
                image.verify()
            counts[layer] += 1
            if info["empty"]:
                empty[layer] += 1
    return size, counts, empty, report["summary"]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--layers", default=DEFAULT)
    parser.add_argument("--routing-only", action="store_true")
    args = parser.parse_args()
    required = [] if args.routing_only else args.layers.split(",")
    keys = sorted(p.parent.name for p in (ROOT/"config/part_details").glob("*/working.yaml"))
    if not keys:
        parser.error("No definitions found")

    def check(key):
        try:
            return verify(key, required)
        except Exception as exc:
            return str(exc)

    issues, total, counts, empty, measures = [], 0, Counter(), Counter(), Counter()
    blanks = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        for key, result in zip(keys, pool.map(check, keys)):
            if isinstance(result, str):
                issues.append(f"- `{key}` — {result}")
                continue
            size, layers, blank, summary = result
            total += size
            counts.update(layers)
            empty.update(blank)
            if blank:
                blanks.append(f"| [{key}](../parts/{key}/oomp_normalized/mcp_assets/) | {', '.join(sorted(blank))} |")
            for name in ("tracks", "vias"):
                measures[name] += summary[name]
    lines = ["# Board inspection assets", "",
             f"**{len(keys)-len(issues):,} of {len(keys):,} boards verified** · {len(issues):,} issues · {total/2**20:,.1f} MiB checked",
             "", f"Routing reports cover {measures['tracks']:,} track elements and {measures['vias']:,} vias.",
             "", "The audit checks saved source and output hashes, generator versions and PNG integrity. "
             "It does not assess electrical correctness. See the [MCP guide](../mcp_server/README.md)."]
    if required:
        lines.extend(["", f"## {sum(counts.values()):,} layer images", "",
                      "An empty plot has no visible marks in the KiCad export. "
                      "Extra layers are cached on demand and counted when present.", "",
                      "| Layer | Images | Empty |", "| --- | ---: | ---: |"])
        for name in sorted(counts):
            lines.append(f"| {name} | {counts[name]:,} | {empty[name]:,} |")
    if blanks:
        lines.extend(["", "<details>", f"<summary>Boards with empty layers ({len(blanks)})</summary>",
                      "", "| Project | Empty exports |", "| --- | --- |", *blanks, "", "</details>"])
    if issues:
        lines.extend(["", "## Needs attention", "", *issues])
    filename = "mcp_assets.md" if required else "mcp_routing.md"
    save(ROOT/"report"/filename, ("\n".join(lines)+"\n").encode())
    print(lines[2], *issues[:5], sep="\n")
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
