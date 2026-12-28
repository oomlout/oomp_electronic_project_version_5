"""Record evidence separately from design interpretation and review."""
import csv
import io
import json
import re
from concurrent.futures import ThreadPoolExecutor
import yaml

from .files import (ATLAS, DEFS, INDEX, REPORT, STATUS, base, check_sources,
                    definitions, digest, encode, load, publish, relative)

AXES = ("identification", "mechanical", "electrical", "explanation", "illustrations", "review")
STATES = ("missing", "partial", "inferred", "verified", "not applicable")
BUSES = {
    "I2C": ({"SCL"}, {"SDA", "SDA/SDIO"}),
    "SPI": ({"SCK", "SCLK"}, {"MOSI", "MISO", "PICO", "POCI"}),
    "UART": ({"TX", "TXD", "TXO"}, {"RX", "RXD", "RXI"}),
    "USB": ({"USB_D+", "D+", "USB_DP"}, {"USB_D-", "D-", "USB_DM"}),
    "I2S": ({"BCLK"}, {"LRCLK", "LRCK"}),
    "CAN": ({"CANH", "CAN_H"}, {"CANL", "CAN_L"}),
}


def interfaces(nets):
    return {name: sorted((a | b) & nets) for name, (a, b) in BUSES.items()
            if a & nets and b & nets}


def form(title, cad):
    tags = [name for name in ("FeatherWing", "shield", "bonnet", "HAT", "breakout",
                              "MicroMod", "Feather", "Qwiic", "STEMMA QT", "easyC")
            if re.search(r"\b" + name + r"\b", title, re.I)]
    if cad.get("outline"):
        w, h = cad["width"], cad["height"]
        tags.append("Landscape" if w > 1.1*h else "Portrait" if h > 1.1*w else "Near square bounds")
    return tags


def blocks(data):
    if isinstance(data, dict):
        for key, value in data.items():
            if key in ("part_id", "block_part_id") and isinstance(value, str) and value:
                yield value
            elif key in ("blocks", "functional_blocks", "instances"):
                yield from blocks(value)
    elif isinstance(data, list):
        for item in data:
            yield from blocks(item)


def inspect(entry, *, raw=False):
    key = entry["id"]
    b = base(key)
    info, manifest, sources = definitions(key)
    cad = info.get("cad", {})
    source_ok = check_sources(manifest, sources)
    assets = {}

    def read(name, path):
        file = b / path
        try:
            data = file.read_bytes()
        except FileNotFoundError:
            return b""
        if data:
            assets[name] = path
        return data

    def table(name):
        data = read(name, "presentation/" + name + ".csv")
        return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))

    def record(name, path):
        return json.loads(read(name, path) or "{}")

    bom, pins = table("bom"), table("pinout")
    refs = record("hashes", "generated_reference.json").get("files", {})
    dims = read("dimensions", "presentation/images/dimensions_a4.pdf")
    dim_ok = bool(cad.get("outline") and dims.startswith(b"%PDF") and
                  digest(dims) == refs.get("images/dimensions_a4.pdf"))
    netlist = record("netlist", "mcp_assets/schematic/netlist.json")
    route = record("routing", "mcp_assets/routing.json")
    layers = record("layers", "mcp_assets/layers.json")
    plots = layers.get("layers", {})
    names = [k for k, v in plots.items() if not v["empty"] and (b/"mcp_assets"/v["path"]).is_file()]
    for name, path in (("page", "../README.md"), ("reference", "presentation/board_reference.pdf"),
                       ("sheets", "mcp_assets/schematic/sheets.pdf"),
                       ("diagram", "presentation/functional_blocks.png"),
                       ("atlas", ATLAS+"/guide.pdf"), ("preview", ATLAS+"/thumb.png")):
        if (b/path).is_file():
            assets[name] = path
    for path in ("presentation/previews/board.webp", "presentation/previews/pcb_studio.webp",
                 "presentation/previews/survey.webp", "presentation/survey.png", "mcp_assets/layers/F.Cu.png"):
        if (b/path).is_file():
            assets["thumbnail"] = path
            break
    block_file = "analysis/functional_blocks.yaml"
    payload = (b/block_file).read_bytes() if (b/block_file).is_file() else b""
    data = json.loads(payload) if payload.lstrip().startswith(b"{") else (load(b/block_file) if payload else {})
    if data:
        assets["blocks"] = block_file
    part_ids = sorted(set(blocks(data)))
    block_ready = bool(data and "diagram" in assets)
    net_ok = bool(netlist.get("board_id") == key and netlist.get("symbols") and
                  netlist.get("counts", {}).get("terminals") and "sheets" in assets)
    route_ok = bool(route.get("board_id") == key and cad.get("pcb_sha256") and
                    route.get("pcb_sha256") == cad["pcb_sha256"] == layers.get("pcb_sha256"))
    nets = {n["net"] for n in route.get("nets", []) if n.get("net")}
    bus = interfaces(nets) if route_ok else {}
    measures = route.get("summary", {})
    title = str(entry["title"]).replace("_", " ").strip()
    if not title or title.lower() in ("working", "main", "board", "pcb"):
        title = info["project_github_repository"].replace("_", " ")
    owner = entry["owner"]
    definition = relative(manifest.parent.parent/"working.yaml")
    axes = {}

    def axis(name, state, action, keys="", extra=()):
        paths = [*extra, *(relative(b/assets[k]) for k in keys.split() if k in assets)]
        axes[name] = dict(state=state, evidence=paths, next_action=action)

    identity = source_ok and title and owner and entry.get("revision") and entry.get("components") == len(cad.get("components", []))
    axis("identification", "verified" if identity else "partial",
         "Confirm the board marking against the source revision." if identity else
         "Reconcile source file hashes and catalogue metadata with the definition.",
         "bom", [definition, relative(manifest)])
    axis("mechanical", "verified" if dim_ok else "partial" if cad.get("outline") else "missing",
         "Check printed dimensions and hole centres against the physical board." if dim_ok else
         "Inspect Edge.Cuts and recover a dimensioned drawing with a matching hash.",
         "dimensions hashes layers", [definition])
    electrical = []
    if not net_ok:
        electrical.append("Locate the parent schematic and check the terminal export.")
    elif netlist.get("scope") == "isolated_sheet":
        electrical.append("Resolve the parent of the isolated sheet.")
    if not pins:
        electrical.append("Inspect both faces for edge contacts and custom connectors.")
    elif any(not p.get("net") for p in pins):
        electrical.append("Resolve blank pin nets against the schematic.")
    if not route_ok or not names:
        electrical.append("Reconcile the PCB hash, routing and saved layer plots.")
    if not bom:
        electrical.append("Check the component list against PCB footprints.")
    axis("electrical", ("partial" if electrical else "inferred") if pins or netlist or nets else "missing",
         " ".join(electrical) or "Cross-check connector numbering, signal roles and supplies against schematic pins.",
         "bom pinout sheets netlist layers routing")
    axis("explanation", "inferred" if block_ready else "partial" if data or "diagram" in assets else "missing",
         "Check each proposed block against schematic terminals." if block_ready else
         "Await the functional block analysis and diagram, then check their references.", "blocks diagram")
    axis("illustrations", "inferred" if "atlas" in assets else "partial" if "thumbnail" in assets else "missing",
         "Compare highlighted pads with both copper faces." if "atlas" in assets else
         "Assess pad and net evidence for an identification guide after the pilot.", "thumbnail reference diagram atlas")
    axis("review", "missing", "Obtain a named, dated documentation review with scope and findings.")
    gaps = [f"{k} · {v['state']}" for k, v in axes.items() if v["state"] not in ("verified", "not applicable")]
    if not net_ok:
        gaps.append("Schematic evidence")
    if not pins:
        gaps.append("Connector evidence")
    if not block_ready:
        gaps.append("Blocks pending")
    if "atlas" not in assets:
        gaps.append("Atlas pending")
    terms = sorted({str(c["oomp_id"] or c["value"] or c["footprint"]) for c in bom} - {""})
    row = dict(id=key, title=title, manufacturer=owner, revision=str(entry["revision"]),
               function=entry["types"], function_source=entry["type_source"], complexity=entry["complexity"],
               component=terms, interface=list(bus), form_factor=form(title, cad), gaps=gaps,
               block_part_id=part_ids, functional_blocks="available" if block_ready else "pending",
               width=cad.get("width"), height=cad.get("height"), components=len(bom), pins=len(pins),
               layers=measures.get("layer_count"), tracks=measures.get("tracks"), vias=measures.get("vias"),
               sheet_count=len(netlist.get("sheets", [])), net_count=len(nets), plots=names,
               schematic_scope=netlist.get("scope", "project" if netlist else None),
               source_hashes_match=source_ok, source_files=len(sources["files"]), pcb_hashes_agree=route_ok,
               interface_nets=bus, assets=assets, status=axes)
    row["applicability"] = {"sheet_annotations": "pending" if net_ok else "not applicable",
                            "outline_overlay": "pending" if cad.get("outline") else "not applicable"}
    if "atlas" in assets:
        row["applicability"] = record("guide_index", ATLAS+"/evidence.json").get("views", row["applicability"])
    if raw:
        return row
    from .categories.working import enrich
    return store(enrich(row))


def store(row):
    key=row["id"]
    b=base(key)
    status = {k: v for k, v in row.items() if k not in ("component", "assets", "gaps")}
    payload = yaml.dump(status, Dumper=getattr(yaml, "CSafeDumper", yaml.SafeDumper),
                        sort_keys=False, allow_unicode=True, width=130)
    changed = publish(b/STATUS, payload)
    if load(b/STATUS) != status:
        raise ValueError("YAML round trip failed for " + key)
    return row, changed


def run():
    entries = sorted(json.loads(INDEX.read_bytes())["boards"], key=lambda r: r["id"])
    if [e["id"] for e in entries] != sorted(p.name for p in DEFS.iterdir() if p.is_dir()):
        raise ValueError("Saved MCP catalogue and board definitions differ")
    rows, changes = [], 0
    with ThreadPoolExecutor(max_workers=2) as pool:
        for row, changed in pool.map(inspect, entries):
            rows.append(row)
            changes += changed
            if len(rows) % 100 == 0:
                print(len(rows), "surveyed,", changes, "changed", flush=True)
    publish(REPORT/"boards.json", encode(rows)+"\n")
    print(len(rows), "surveyed,", changes, "changed")
    return rows
