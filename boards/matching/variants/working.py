"""Compare reviewed land patterns and contact topology independently."""

import hashlib
import json
import math
from pathlib import Path

import yaml

from . import packages

CONFIG = (
    Path(__file__).resolve().parents[3]
    / "config/component_matching/switch/working.yaml"
)
SWITCHES = yaml.safe_load(CONFIG.read_bytes())
LIMITS = SWITCHES["probable_geometry"]
PACKAGE_CONFIG = CONFIG.parents[1] / "variants/working.yaml"
PACKAGES = yaml.safe_load(PACKAGE_CONFIG.read_bytes())["families"]
POLICY = SWITCHES["families"] | PACKAGES


def fingerprint(parts):
    """Bind the cached matcher to drawing revisions, including missing files."""
    h = hashlib.sha256(Path(__file__).read_bytes() + CONFIG.read_bytes())
    h.update(PACKAGE_CONFIG.read_bytes())
    h.update(Path(packages.__file__).read_bytes())
    for spec in POLICY.values():
        for file, expected in assets(parts / spec["oomp_id"], spec):
            h.update(file.read_bytes() if file.is_file() else b"missing")
    return h.digest()


def assets(directory, spec):
    yield directory / "data/datasheet.pdf", spec["datasheet_sha256"]
    if spec.get("module_sha256"):
        yield (
            directory / "data/kicad/machine_solder" / (spec["oomp_id"] + ".kicad_mod"),
            spec["module_sha256"],
        )


def verified(directory):
    for spec in POLICY.values():
        if directory.name == spec["oomp_id"]:
            return all(
                f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == expected
                for f, expected in assets(directory, spec)
            )
    return False


def layout(pcb):
    rotation = pcb.get("position", {}).get("rotation_kicad", 0)
    pads = []
    for pad in pcb["pads"]:
        pos = pad["local_position"]
        angle = (pos.get("rotation", 0) - rotation) % 180
        w, h = pad["size"]["x"], pad["size"]["y"]
        if angle == 90:
            w, h = h, w
            angle = 0
        drill = pad.get("drill", {})
        pads.append(
            {
                "pin": str(pad["number"]),
                "x": pos["x"],
                "y": pos["y"],
                "w": w,
                "h": h,
                "shape": pad["shape"],
                "mount": pad["type"],
                "angle": angle,
                "drill": drill.get("diameter"),
                "net": pad.get("net") or None,
            }
        )
    for axis in ("x", "y"):
        mid = (min(p[axis] for p in pads) + max(p[axis] for p in pads)) / 2
        for p in pads:
            p[axis] = round(p[axis] - mid, 5) or 0
    return sorted(pads, key=lambda p: (p["y"], p["x"], p["pin"]))


def token(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()[:12]


def signatures(pads):
    geom = token([{k: v for k, v in p.items() if k != "net"} for p in pads])
    table = {}
    nets = [
        None if not p["net"] else table.setdefault(p["net"], len(table)) for p in pads
    ]
    return geom, token([geom, nets])


def compare_lands(lands, sites, spec, deviations, probable_only=False):
    """Measure every land independently in the drawing's local axes."""
    if len(lands) != len(sites) or not lands:
        return "check contact count"
    if any(
        p["angle"]
        or p["shape"] not in ("rect", "roundrect")
        or p["drill"]
        or p["mount"] != "smd"
        or not all(math.isfinite(p[k]) for k in ("x", "y", "w", "h"))
        for p in lands
    ):
        return "check land shape or rotation"
    for key, i in (("x", 0), ("y", 1)):
        delta = max(abs(p[key] - site[i]) for p, site in zip(lands, sites))
        deviations[key + "_mm"] = round(delta, 8)
    for key, nominal in zip(("w", "h"), spec["pad"]):
        delta = max(abs(p[key] / nominal - 1) for p in lands)
        deviations[key + "_percent"] = round(delta * 100, 8)
    offset = max(deviations["x_mm"], deviations["y_mm"])
    size = max(deviations["w_percent"], deviations["h_percent"])
    if offset > LIMITS["max_center_offset_mm"]:
        return "different contact centres"
    if size > LIMITS["max_dimension_change_percent"]:
        return "different land dimensions"
    if not probable_only and not offset and all(p["shape"] == "rect" for p in lands):
        if not size:
            return "nominal"
        if spec["order"] == "EVQ-Q2K02W" and all(
            (p["w"], p["h"]) == (3.2, 1.2) for p in lands
        ):
            return "minimum met"
    return "probable"


def switch_lands(pads):
    # A slight Y stagger must not reverse terminal order within a contact row.
    lands = [p for p in pads if p["mount"] == "smd"]
    n = len(lands) // 2
    return [
        p for row in (lands[:n], lands[n:]) for p in sorted(row, key=lambda p: p["x"])
    ]


def physical(spec, pads, footprint, deviations):
    alternate = footprint in spec.get("probable_footprints", [])
    if footprint not in spec["footprints"] and not alternate:
        return "alternate footprint"
    lands = switch_lands(pads)
    holes = [p for p in pads if p["mount"] == "np_thru_hole"]
    slide = spec["form"] == "DPDT"
    if (
        len(lands) != (6 if slide else 4)
        or len(holes) != (2 if slide else 0)
        or len(lands) + len(holes) != len(pads)
    ):
        return "check contact and hole count"
    x, y = [v / 2 for v in spec["span"]]
    columns = (-x, 0, x) if slide else (-x, x)
    sites = [(a, b) for b in (-y, y) for a in columns]
    if slide and any(
        p["x"] != x
        or p["y"]
        or not abs(p["drill"] - spec["hole_diameter"])
        <= spec.get("hole_tolerance", 0) + 1e-9
        or p["pin"]
        or p["net"]
        or p["shape"] != "circle"
        for p, x in zip(holes, (-spec["hole_pitch"] / 2, spec["hole_pitch"] / 2))
    ):
        return "different locating holes"
    return compare_lands(lands, sites, spec, deviations, alternate)


def electrical(spec, pads, unit, connectivity):
    signal = switch_lands(pads)
    named = [p["pin"] for p in signal]
    nets = [p["net"] for p in signal]
    if not unit.get("pins"):
        return "missing schematic pins"
    if any(c["status"] == "disagree" for c in connectivity.get("comparisons", [])):
        return "net conflict"
    pinmap = {str(p["number"]): p.get("name") for p in unit["pins"]}
    symbol = unit.get("library_id", "").split(":")[-1].upper()
    if spec["form"] == "DPDT":
        if named != spec.get("terminals", list("123456")) or set(pinmap) != set(named):
            return "check pole mapping"
        if "terminals" in spec and (
            symbol not in spec["symbols"]
            or any(pinmap[n] not in (n, n[0]) for n in named)
        ):
            return "check pole mapping"
        if "DPDT" not in symbol and symbol != "AYZ0202":
            return "check switch symbol"
        if not any(
            nets[i + 1] and any(n and n != nets[i + 1] for n in [nets[i], nets[i + 2]])
            for i in (0, 3)
        ):
            return "check common terminals"
    else:
        if len(signal) != 4 or set(pinmap) != set(named):
            return "check contact labels"
        allowed = spec["symbols"]
        if symbol not in allowed or [
            {pinmap[n] for n in named[i : i + 2]} for i in (0, 2)
        ] not in ([{"P", "P1"}, {"S", "S1"}], [{"S", "S1"}, {"P", "P1"}]):
            return "check contact pairs"
        if not all(nets):
            return "open contact"
        if nets[0] != nets[1] or nets[2] != nets[3] or nets[0] == nets[2]:
            return "net conflict"
    if not connectivity.get("available") or not any(
        c["status"] == "agree" for c in connectivity.get("comparisons", [])
    ):
        return "missing net corroboration"
    return "consistent"


def evidence_unit(family, unit, units):
    """Combine disjoint poles or shield and signal units for known symbols."""
    count = {"EG1390": 6, "4UCONN-20329": 11}.get(family)
    if (
        count
        and units
        and len(units) == 2
        and all(u.get("library_id") == unit.get("library_id") for u in units)
    ):
        pins = [p for u in units for p in (u.get("pins") or [])]
        if len(pins) == len({p.get("number") for p in pins}) == count:
            return dict(unit, pins=pins)
    return unit


def assess(family, info, pcb, unit, connectivity):
    spec = POLICY[family]
    try:
        pads = layout(pcb)
        geom, wiring = signatures(pads)
        footprint = pcb.get("library_id", "").split(":")[-1].upper()
        deviations = {}
        if family in PACKAGES:
            # Measure back-side dual rows in drawing coordinates. The
            # independent side check below still holds them for review.
            if spec["form"] == "dual_row" and pcb.get("side") == "back":
                pads = [dict(p, y=-p["y"]) for p in pads]
            land, circuit = packages.inspect(
                spec, pads, footprint, unit, connectivity, compare_lands, deviations
            )
        else:
            land = physical(spec, pads, footprint, deviations)
            circuit = electrical(spec, pads, unit, connectivity)
    except (KeyError, TypeError, IndexError, ValueError, AttributeError):
        return {
            "decision": "review",
            "reason": "Missing geometry or pin evidence.",
        }
    hold = []
    if (
        not info.get("drawing_verified")
        or info["order"] != spec["order"]
        or info["pins"] != spec.get("pins", 6 if spec["form"] == "DPDT" else 2)
    ):
        hold.append("catalogue reference needs verification")
    if land not in ("nominal", "minimum met", "probable"):
        hold.append(land)
    if circuit != "consistent":
        hold.append(circuit)
    if pcb.get("side") != "front":
        hold.append("verify mirrored pin numbering")
    status = (
        "conflict" if circuit == "net conflict" else ("review" if hold else "family")
    )
    reason = (
        "; ".join(hold)
        if hold
        else f"{family} contact map consistent, {land} geometry. Representative family only."
    )
    return {
        "decision": status,
        "geometry": geom,
        "wiring": wiring,
        "footprint": land,
        "deviations": deviations,
        "contacts": circuit,
        "order_confirmed": False,
        "reason": reason,
    }
