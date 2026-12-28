"""Classify an occurrence by use and measured contact geometry, without renumbering it."""

import math
import re
from collections import defaultdict
from statistics import median
from ..catalogue.headers.working import describe, connected
from ..catalogue.rails.working import label

PITCHES = (0.4, 0.5, 0.8, 1, 1.25, 1.27, 1.5, 2, 2.5, 2.54, 3.5, 3.81, 5, 5.08)
PROTOCOLS = (
    "swd",
    "isp",
    "jtag",
    "updi",
    "i2c",
    "spi",
    "uart",
    "usb",
    "can",
    "rs485",
    "i2s",
    "one_wire",
)
LABELS = {
    "arduino_shield": "Arduino shield",
    "power_and_data": "Power and data",
    "gpio": "GPIO",
    "jst": "JST",
    "i2c": "I²C",
    "swd": "SWD",
    "spi": "SPI",
    "uart": "UART",
    "isp": "ISP",
    "jtag": "JTAG",
    "usb": "USB",
    "updi": "UPDI",
    "i2s": "I²S",
    "can": "CAN",
    "rs485": "RS-485",
    "sh": "SH",
    "ph": "PH",
    "xh": "XH",
    "gh": "GH",
    "data": "Data only",
    "unclassified": "Unclassified",
    "ground": "Return only",
}


def title(key):
    if key.endswith("_mm"):
        return key[:-3].replace("_", ".") + " mm"
    return LABELS.get(key, key.replace("_", " ").capitalize())


def pitch_key(mm):
    return f"{mm:g}".replace(".", "_") + "_mm"


def nominal(value):
    nearest = min(PITCHES, key=lambda mm: abs(value - mm))
    # Keep close standards (1.25 vs 1.27, 2.50 vs 2.54) distinct.
    gap = min(abs(v - nearest) for v in PITCHES if v != nearest)
    return nearest if abs(value - nearest) < min(0.035, 0.45 * gap) else None


def geometry(pads, fp, shield=False):
    """Use regular contact grids only. Locking rows can alternate across their axis."""
    contacts = [
        p
        for p in pads
        if p.get("number")
        and p.get("xy_mm")
        and not re.match(r"^(?:MT|MP|MH|SHIELD|HOLD|TAB)", str(p["number"]), re.I)
    ]
    if "JST" in fp:
        numeric = [p for p in contacts if str(p["number"]).isdigit()]
        if len(numeric) >= 2:
            contacts = numeric
    if ("COMBO" in fp or "COMBINED" in fp or "CASTEL" in fp) and len(contacts) > 1:
        # Alternative lands sometimes alternate sides. Measure the centre
        # of each pair, only when their electrical assignments agree.
        pairs = defaultdict(list)
        for p in contacts:
            pairs[re.sub(r"(?:[ABC]|-2)$", "", str(p["number"]))].append(p)
        match = re.search(r"1X(\d+)", fp)
        if (
            match
            and len(pairs) == int(match[1])
            and all(len(v) == 2 for v in pairs.values())
        ):
            if any(len({p.get("net") for p in pair}) > 1 for pair in pairs.values()):
                return len(pairs), None, None
            contacts = [
                {"xy_mm": [median(p["xy_mm"][axis] for p in pair) for axis in (0, 1)]}
                for pair in pairs.values()
            ]
    pts = [p["xy_mm"] for p in contacts]
    count = len(pts)
    if count < 2:
        return count, None, None
    if shield:
        # Segmented Uno rails are not a dual row and include a nonstandard gap.
        runs = 0
        for axis in (0, 1):
            for x, y in pts:
                if any(
                    abs(v[axis] - (x, y)[axis] - 2.54) < 0.03
                    and abs(v[1 - axis] - (x, y)[1 - axis]) < 0.3
                    for v in pts
                ):
                    runs += 1
        return count, 2.54 if runs >= 12 else None, "multi_bank"
    if count > 150:
        return count, None, None
    if count == 2:
        return count, nominal(math.dist(*pts)), "single_row"
    limit = 0.31 if "LOCK" in fp else 0.08
    for axis in (0, 1):
        lines = []
        for pt in sorted(pts, key=lambda p: p[axis]):
            if not lines or pt[axis] - lines[-1][0][axis] > limit:
                lines.append([])
            lines[-1].append(pt)
        if (
            len(lines) > 3
            or len({len(line) for line in lines}) != 1
            or len(lines[0]) < 2
        ):
            continue
        if len(lines) > 1:
            transverse = sorted(median(p[axis] for p in line) for line in lines)
            if any(
                not 0.35 <= b - a <= 5.1 for a, b in zip(transverse, transverse[1:])
            ):
                continue
        steps = []
        for line in lines:
            coordinates = sorted(p[1 - axis] for p in line)
            steps.extend(b - a for a, b in zip(coordinates, coordinates[1:]))
        pitch = nominal(median(steps))
        if not pitch or any(abs(v - pitch) > 0.055 for v in steps):
            continue
        declared = re.search(r"(?:^|_)([123])X0*(\d+)(?!\d)", fp)
        if declared and int(declared[1]) != len(lines):
            continue
        return count, pitch, ("single_row", "dual_row", "triple_row")[len(lines) - 1]
    return count, None, None


def purpose(types, nets, path, shield):
    if shield:
        return "arduino_shield"
    types = set(types)
    known = {str(n) for n in nets if connected(n)}
    rail = {n for n in known if label(n) == "supply"}
    other = {n for n in known if label(n) not in ("supply", "return")}
    if not known or types.intersection({"open", "prototype_strip"}):
        return "unclassified"
    if not other:
        return "power" if rail else "ground"
    if types and types <= {
        "power",
        "power_input",
        "power_output",
        "battery",
        "power_return",
    }:
        return "power" if types != {"power_return"} else "ground"
    if (
        path.startswith(("connector/battery", "connector/power"))
        and not types
        and len(other) <= 1
        and len(known) <= 2
    ):
        return "power"
    signals = " ".join(n.upper() for n in other)
    if "SCL" in signals and "SDA" in signals:
        types.add("i2c")
    if path.startswith("connector/i2c/") and len(other) >= 2:
        types.add("i2c")
    if path.endswith("/gpio") or re.search(r"\bGPIO[_-]?\d+", signals):
        types.add("gpio")
    if "swd" in types or "isp" in types or "jtag" in types or "updi" in types:
        return next(t for t in PROTOCOLS if t in types)
    if "gpio" in types:
        return "gpio"
    protocols = [t for t in PROTOCOLS if t in types]
    if len(protocols) == 1:
        return protocols[0]
    meaningful = types - {
        "unresolved",
        "device",
        "fanout",
        "supply_control",
        "power",
        "power_input",
        "power_output",
        "power_return",
    }
    named = any(
        not re.match(r"(?i)^(?:Net-\(|N\$|N-?\d+$|unnamed|[+-]$)", n) for n in other
    )
    if not meaningful and not named:
        return "unclassified"
    if types.intersection({"motor", "contacts", "antenna", "audio", "led_output"}):
        return "unclassified"
    has_supply = rail or types.intersection(
        {"supply_control", "power", "power_input", "power_output", "battery"}
    )
    return "power_and_data" if has_supply else "data"


def classify(d):
    records = d.get("header_functions") or describe(d)
    headers = {(h["block"], h["ref"]): h for h in records}
    result = defaultdict(list)
    for b in d["blocks"]:
        path = b["category_path"]
        for r in dict.fromkeys([b["primary"], *b["supporting"]]):
            c = d["components"][r]
            fp = str(c.get("footprint") or "").split(":")[-1].upper()
            value = str(c.get("value") or "").upper()
            h = headers.get((b["id"], r))
            jst = "JST" in fp or (
                path.startswith("connector/") and "JST" in value and r == b["primary"]
            )
            shield = bool(
                re.search(
                    r"UNO_R3|DUEMILANOVE|ARDUINO(?:_?R3|_UNO|$|-NOHOLE|-BPLACE)", fp
                )
                and len(c["pads"]) >= 26
            )
            if not (h or jst or shield):
                continue
            if (
                not h
                and not shield
                and not path.startswith("connector/")
                and not re.match(r"^(?:CONN|JP?|X)\d", r)
            ):
                continue
            form = "jst" if jst else "header"
            types = h["types"] if h else []
            nets = [
                p["net"]
                for p in c["pins"]
                if not (jst and re.match(r"^(MT|NC|MP|MH)", str(p["pin"]), re.I))
            ]
            role = purpose(types, nets, path, shield)
            count, pitch, row = geometry(c["pads"], fp, shield)
            series = None
            if jst:
                match = re.search(r"JST[ _-]*(SH|PH|GH|XH)(?![A-Z])", fp + " " + value)
                if match:
                    series = match[1].lower()
            suffix = [form]
            if series:
                suffix.append(series)
            if pitch is not None:
                suffix.append(pitch_key(pitch))
            if row and row != "single_row":
                suffix.append(row)
            route = ["functional_block", "connector", role, *suffix]
            result[b["id"]].append(
                dict(
                    ref=r,
                    role=role,
                    form=form,
                    series=series,
                    contacts=count,
                    pitch_mm=pitch,
                    rows=row,
                    types=types,
                    footprint=fp,
                    path=route,
                )
            )
    return dict(result)


def caption(c):
    what = title(c["role"])
    if c["form"] == "jst":
        what += " · JST" + (" " + title(c["series"]) if c["series"] else "")
    elif c["role"] != "arduino_shield":
        what += " header"
    count = c["contacts"]
    rows = {"dual_row": 2, "triple_row": 3}.get(c["rows"])
    parts = [f"{rows} × {count // rows}" if rows else f"{count} pads"] if count else []
    if c["pitch_mm"]:
        parts.append(f"{c['pitch_mm']:g} mm")
    return what, " · ".join(parts)
