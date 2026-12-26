"""Select literal net matches only. Keep schematic and board identities distinct."""
from collections import defaultdict
import gzip
import json
import re
from .files import base, definitions, check_sources, digest
from .survey import interfaces

SUPPLY = re.compile(r"^(VCC|VBAT[T]?|VDD|VIN|3V3|3\.3V|5V|\+5V|GND)$")


def concordance(symbols, features):
    pins = {(s["reference"], str(p["pin"]), p["net"])
            for s in symbols for p in s["pins"] if p.get("net")}
    by_ref = defaultdict(list)
    agreed = defaultdict(list)
    for net, items in features.items():
        for pad in items:
            if pad["kind"] != "pad":
                continue
            ref = pad["reference"]
            by_ref[ref].append(pad)
            if (ref, str(pad["number"]), net) in pins and pad.get("net") == net:
                agreed[net].append(pad)
    return by_ref, agreed


def candidates(symbols, agreed):
    pairs = []
    for cap in symbols:
        ref = cap["reference"]
        if not re.fullmatch(r"C\d+", ref) or len(cap["pins"]) != 2:
            continue
        nets = {pin.get("net") for pin in cap["pins"]}
        if len(nets) != 2 or "GND" not in nets:
            continue
        rail = next(iter(nets - {"GND"}))
        if not rail or not SUPPLY.fullmatch(rail):
            continue
        refs = set.intersection(*({p["reference"] for p in agreed.get(n, [])} for n in nets))
        if ref in refs:
            for ic in sorted(refs):
                if re.fullmatch(r"(IC|U)\d+", ic):
                    pairs.append((ref, rail, ic))
    return pairs


def collect(key):
    info, manifest, sources = definitions(key)
    if not check_sources(manifest, sources):
        raise ValueError("Source mismatch " + key)
    b = base(key)
    m = b / "mcp_assets"
    cad = info["cad"]
    hashes = {}

    def checked(folder, name, sha):
        path = folder / name
        data = path.read_bytes()
        if digest(data) != sha:
            raise ValueError(f"Stale evidence {path}")
        hashes[path.relative_to(b).as_posix()] = sha
        return data

    checked(b, cad["pcb"], cad["pcb_sha256"])
    routing = json.loads((m/"routing_manifest.json").read_bytes())
    if routing["pcb_sha256"] != cad["pcb_sha256"]:
        raise ValueError("Different routing source")
    features = json.loads(gzip.decompress(checked(m, "features.json.gz", routing["files"]["features.json.gz"])))
    sch = m/"schematic"
    manifest = json.loads((sch/"manifest.json").read_bytes())
    circuit = json.loads(checked(sch, "netlist.json", manifest["files"]["netlist.json"]))
    sheets = checked(sch, "sheets.pdf", manifest["files"]["sheets.pdf"])
    if circuit["board_id"] != key or circuit.get("scope") == "isolated_sheet":
        raise ValueError("Expected project netlist")
    by_ref, agreed = concordance(circuit["symbols"], features)
    rails = sorted(n for n in agreed if SUPPLY.fullmatch(n))
    buses = interfaces(set(agreed))
    signals = sorted(set().union(*buses.values()))
    if "I2S" in buses and "DIN" in agreed:
        signals.append("DIN")
    if "SPI" in buses and "SS" in agreed:
        signals.append("SS")
    pairs = candidates(circuit["symbols"], agreed)
    parts = {c["reference"]: c for c in cad["components"] if by_ref.get(c["reference"])}
    evidence = dict(id=key, sha256=hashes, buses=buses, rails=rails, signals=signals,
                    candidate_capacitor_rail_ic=pairs, references=sorted(parts),
                    omitted=sorted(c["reference"] for c in cad["components"] if c["reference"] not in parts),
                    pads={n: [[p["reference"], p["number"], p["position"]] for p in agreed[n]]
                          for n in rails + signals},
                    scope="Exact reference, pad number and net matches. Roles inferred. No continuity or voltage checks.")
    return info, features, by_ref, agreed, parts, sheets, evidence
