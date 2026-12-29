"""Derive display circuits without changing harvested pin ownership or design IDs."""

from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
import math, json, re
import yaml

from project_config import ROOT
from ..examples.working import canonical
from ..connectors.working import classify, caption

GROUND = re.compile(r"(?:[ADP]?GND|VSS|0V)", re.I)
SUPPLY = re.compile(r"(?:[ADIO]?V(?:DD|CC)(?:IO|A|D|[0-9]+)?|VIO|VBAT|VUSB)", re.I)
REGULATORS = {"linear_regulator", "switching_converter", "charge_pump"}
BYPASS = "power_supply/bypass"


def load_analysis(row):
    p = (
        ROOT
        / "parts"
        / row["project_id"]
        / "oomp_normalized/analysis/functional_blocks.yaml"
    )
    raw = p.read_bytes()
    if sha256(raw).hexdigest() != row["analysis_sha256"]:
        raise ValueError(f"Unreconciled analysis {p}")
    d = (
        json.loads(raw)
        if raw.lstrip().startswith(b"{")
        else yaml.load(raw, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    )
    if (d["project_id"], d["short"]) != (row["project_id"], row["short"]):
        raise ValueError(p)
    return d


def pad(c, pin):
    hits = [
        p["xy_mm"]
        for p in c.get("pads", [])
        if str(p["number"]) == str(pin["pin"])
        and p["net"] == pin["net"]
        and p.get("xy_mm")
    ]
    return hits[0] if len(hits) == 1 else None


def grounds(c):
    return {p["net"] for p in c["pins"] if GROUND.fullmatch(p.get("net") or "")}


def rail_cap(c):
    pins = c["pins"]
    if len(pins) != 2 or len(grounds(c)) != 1:
        return
    signal = [p for p in pins if p["net"] and p["net"] not in grounds(c)]
    if len(signal) == 1:
        return signal[0]


def connection_role(pin, is_reg):
    name = str(pin.get("name") or "").upper()
    if is_reg:
        if name in {"IN", "VIN", "INPUT", "V_IN"}:
            return "Input"
        if name in {"OUT", "VOUT", "OUTPUT", "V_OUT"}:
            return "Output"
    if SUPPLY.fullmatch(name):
        return "Local"


def support(d):
    """Use explicit membership first. Suggest nearby ICs only for loose bypass blocks."""
    components = d["components"]
    candidates = defaultdict(list)
    caps = []
    result = defaultdict(list)
    primary = {b["id"]: b["primary"] for b in d["blocks"]}
    owners = Counter(r for b in d["blocks"] for r in [b["primary"], *b["supporting"]])
    for b in d["blocks"]:
        bid = b["id"]
        r = b["primary"]
        role = b["category_path"].split("/")
        reg = len(role) > 1 and role[0] == "power_supply" and role[1] in REGULATORS
        if b["category_path"] == BYPASS and not b["supporting"]:
            caps.append((r, None, bid))
        else:
            caps.extend(
                (ref, bid, bid)
                for ref in b["supporting"]
                if re.fullmatch(r"C[0-9]+", ref)
            )
        for ref in [r, *b["supporting"]]:
            if not re.fullmatch(r"(?:U|IC)[0-9]+", ref):
                continue
            c = components[ref]
            for pin in c["pins"]:
                kind = connection_role(pin, reg and ref == r)
                if not kind or not pin["net"]:
                    continue
                for ground in grounds(c):
                    candidates[pin["net"], ground].append(
                        (bid, ref, kind, pin, pad(c, pin))
                    )
    for ref, parent, origin in caps:
        if not re.fullmatch(r"C[0-9]+", ref) or owners[ref] != 1:
            continue
        c = components[ref]
        p = rail_cap(c)
        if not p:
            continue
        rail = p["net"]
        ground = next(iter(grounds(c)))
        xy = pad(c, p)
        choices = {}
        for bid, r, kind, pin, point in candidates[rail, ground]:
            if parent and parent != bid:
                continue
            dist = math.dist(xy, point) if xy and point else math.inf
            key = bid, r, kind
            if key not in choices or dist < choices[key][0]:
                choices[key] = dist, pin
        if not choices:
            continue
        order = sorted(choices, key=lambda key: choices[key][0])
        bid, r, kind = order[0]
        # Supporting ICs compete for proximity, but a nearby pin in an array
        # does not establish which member of that bank a shared cap serves.
        if owners[r] != 1 or r != primary[bid]:
            continue
        dist, pin = choices[order[0]]
        if parent and len(choices) != 1:
            continue
        if not parent and (
            dist > 3.5
            or any(
                not math.isfinite(choices[key][0]) or choices[key][0] <= dist * 1.3
                for key in order[1:]
            )
        ):
            continue
        child = dict(
            reference=ref,
            value=c.get("value") or "",
            rail=rail,
            return_net=ground,
            role=kind + " bypass",
            owner=r,
            supply_pin=pin["name"],
            source_block=origin,
            basis="recorded" if parent else "inferred",
        )
        if not parent:
            child["distance_mm"] = round(dist, 2)
        result[bid].append(child)
    return {
        k: sorted(v, key=lambda c: (c["role"], c["reference"]))
        for k, v in result.items()
    }


def description(c):
    extra = (
        f" (inferred, {c['distance_mm']:.2f} mm)" if c["basis"] == "inferred" else ""
    )
    return (
        f"{c['role']} · {c['reference']} {c['value']} · {c['rail']} to {c['return_net']}"
        + extra
    )


LABELS = {
    "adc": "ADC",
    "dac": "DAC",
    "i2c": "I²C",
    "spi": "SPI",
    "usb": "USB",
    "led": "LED",
    "rc_filter": "RC filter",
    "bypass": "Rail bypass",
    "mosfet": "MOSFET",
    "addressable_led": "Addressable LED",
    "stemma_qt": "STEMMA QT",
    "castellated": "Castellated I/O",
    "dual_i2c": "I²C level shift",
    "contact": "Test contacts",
}


def label(v):
    return LABELS.get(v, v.replace("_", " ").capitalize())


def project(d, web):
    blocks = {b["id"]: b for b in d["blocks"]}
    paths = {b["id"]: canonical(b["path"]) for b in web["blocks"]}
    if blocks.keys() != paths.keys():
        raise ValueError(d["short"])
    children = support(d)
    connectors = classify(d)
    attached = {
        c["source_block"]: bid
        for bid, cs in children.items()
        for c in cs
        if c["source_block"] != bid
    }
    components = d["components"]
    names = {}
    by_path = defaultdict(list)
    for bid, b in blocks.items():
        path = paths[bid]
        ref = b["primary"]
        value = str(components[ref].get("value") or "")
        what = label(path[2])
        if path[2] == "bypass":
            pin = rail_cap(components[ref]) if re.fullmatch("C[0-9]+", ref) else None
            what = (pin["net"] + " rail bypass") if pin else "Bypass"
            if bid in attached:
                what = (
                    "Local bypass for "
                    + blocks[attached[bid]]["primary"]
                    + " (inferred)"
                )
        elif path[2] == "i2c" and len(path) > 3:
            what = label(path[3]) + " · I²C"
        elif path[1] == "connector" and b["label"].lower() not in {
            "header",
            "connector",
            what.lower(),
        }:
            what = b["label"] + (
                " header"
                if path[2] == "header" and "header" not in b["label"].lower()
                else ""
            )
        elif path[1] == "sensor" and len(path) > 3:
            what = label(path[2]) + " sensor"
        elif path[1] == "level_translation":
            what = label(path[-1])
        elif path[1] == "controller" and path[2] == "microcontroller":
            what = "Microcontroller"
        elif path[1] == "indicator" and path[2] == "status":
            what = b["label"]
        elif path[2] == "handshake":
            what = b["label"]
        if d["short"] == "6e8748":
            if ref == "U106":
                what, value = "Serial ADC", "AD7680 / AD7940 ?"
            if ref == "J1":
                value = "8 pins · 3.3 V in"
            if path[2] == "multiplexer":
                what = "Hall multiplexers"
        primary = next((c for c in connectors.get(bid, []) if c["ref"] == ref), None)
        if primary and path[1] == "connector":
            use, dimension = caption(primary)
            path = tuple(primary["path"])
            if primary["role"] != "unclassified" and d["short"] != "6e8748":
                what = use
            if d["short"] == "6e8748":
                dimension += " · 3.3 V in"
            if dimension:
                value = dimension
        curated = d.get("membership_method")=="proposal" and d.get("preserve_roles",False)
        if curated:
            what=b["label"]
            path=paths[bid]
            if value=="~":
                value=components[ref].get("footprint","").split(":")[-1]
        names[bid] = dict(name=what, model=value, ref=ref)
        if bid not in attached:
            separate = (
                bid if curated or path[2] in REGULATORS else what if path[2] == "bypass" else ""
            )
            by_path[path, separate].append(bid)
    groups = []
    for (path, _), members in by_path.items():
        first = names[members[0]]
        name = first["name"]
        models = Counter(names[m]["model"] for m in members)
        refs = [names[m]["ref"] for m in members]
        detail = " · ".join(
            (f"{n} × " if n > 1 else "") + str(v) for v, n in models.most_common(2)
        )
        if len(models) > 2:
            detail += f" + {len(models) - 2} more"
        if len(members) == 1:
            detail = refs[0] + (" · " + detail if detail else "")
        if d["short"] == "6e8748" and path[2] == "multiplexer":
            sensors = Counter(
                components[r]["value"] for m in members for r in blocks[m]["supporting"]
            )
            detail += " · " + " · ".join(f"{n} × {v}" for v, n in sensors.items())
        ids = []
        for m in members:
            ids.append(m)
            ids.extend(
                c["source_block"] for c in children.get(m, []) if c["source_block"] != m
            )
        groups.append(dict(name=name, detail=detail, path=path, role=path[1], ids=ids))
    if Counter(i for g in groups for i in g["ids"]) != Counter(blocks.keys()):
        raise ValueError(d["short"])
    pattern = web["pattern"]
    if not pattern and d.get("board_pattern"):
        key = d["board_pattern"]
        specs = yaml.safe_load(
            (ROOT / "config/functional_blocks/board_patterns.yaml").read_bytes()
        )
        pattern = next(
            spec.get("source_path", spec["path"]) + [ex["vendor"]]
            for spec in specs
            for ex in spec.get("examples", [])
            if ex.get("source_pattern") == key
        )
        if "_".join(pattern) != key:
            raise ValueError(key)
    return dict(
        groups=groups,
        support=children,
        names=names,
        pattern=pattern,
        connectors=connectors,
    )


@lru_cache(maxsize=1)
def published():
    p = ROOT / "report/functional_blocks/squares/index.js"
    if not p.exists():
        return {}
    return json.loads(p.read_bytes().split(b"=", 1)[1].rstrip(b";\r\n")).get(
        "circuits", {}
    )
