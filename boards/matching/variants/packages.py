"""Evidence checks for reviewed non-switch footprints in the intake."""


def diode(spec, pads, pinmap):
    # Rotate 180 degrees for an A-left drawing. Never exchange cathode and anode.
    lands = sorted(pads, key=lambda p: p["x"])
    x = spec["span"] / 2
    reason = "consistent"
    if (
        len(lands) != 2
        or pinmap not in ({"C": "C", "A": "A"}, {"1": "C", "2": "A"})
        or {p["pin"] for p in lands} != set(pinmap)
    ):
        reason = "check diode polarity"
    elif not all(p["net"] for p in lands) or lands[0]["net"] == lands[1]["net"]:
        reason = "check diode nets"
    return lands, [(-x, 0), (x, 0)], reason


def dual_row(spec, pads, pinmap, symbol):
    # The reviewed Eagle drawings put pin 1 at bottom left. Rotate the
    # catalogue module a quarter turn, retaining its numbered pad order.
    n = spec["pins"] // 2
    x = [(i - (n - 1) / 2) * spec["pitch"] for i in range(n)]
    y = spec["span"] / 2
    sites = [(a, y) for a in x] + [(a, -y) for a in reversed(x)]
    lands = sorted(pads, key=lambda p: int(p["pin"]))
    numbers = [str(i) for i in range(1, 2 * n + 1)]
    if (
        symbol != spec["symbol"]
        or [p["pin"] for p in lands] != numbers
        or set(pinmap) != set(numbers)
        or any(abs(p["x"] - site[0]) > 1e-6 for p, site in zip(lands, sites))
    ):
        return lands, sites, "check package symbol and numbering"
    supply, ground = ("1", "20") if n == 10 else ("8", "4")
    nets = {p["pin"]: p["net"] for p in pads}
    if (
        (pinmap[supply], pinmap[ground]) not in (("VDD", "VSS"), ("VCC", "GND"))
        or not nets[supply]
        or not nets[ground]
        or nets[supply] == nets[ground]
    ):
        return lands, sites, "check power pins"
    return lands, sites, "consistent"


def micro_usb(spec, pads, pinmap):
    # 4UCON 20329 sheet 1. Check the signal row separately from shell
    # metalwork. Only allow observed anchor drills and centre patterns.
    signals = ["VBUS", "D-", "D+", "ID", "GND"]
    numbered = {p["pin"]: p for p in pads if p["pin"]}
    lands = [numbered[k] for k in signals if k in numbered]
    sites = [(i * spec["span"] / 4, -1.325) for i in range(-2, 3)]
    anchors = {
        "SPRT@1": (-3.3, -1.45),
        "SPRT@2": (3.3, -1.45),
        "SPRT@3": (-3.6, 1.35),
        "SPRT@4": (3.6, 1.35),
    }
    base = {"BASE@1": (-0.75, 1.45), "BASE@2": (0.75, 1.45)}
    holes = [p for p in pads if not p["pin"]]
    if (
        len(pads) != 13
        or set(numbered) != set(signals) | anchors.keys() | base.keys()
        or [(p["x"], p["y"], p["drill"]) for p in holes]
        != [(-1.95, -0.55, 0.7), (1.95, -0.55, 0.7)]
        or any(
            p["mount"] != "np_thru_hole" or p["net"] or p["shape"] != "circle"
            for p in holes
        )
        or any(
            numbered[k]["mount"] != "smd"
            or numbered[k]["drill"]
            or (numbered[k]["x"], numbered[k]["y"]) != pos
            for k, pos in base.items()
        )
        or any(
            numbered[k]["mount"] != "thru_hole"
            or (numbered[k]["x"], numbered[k]["y"]) != pos
            for k, pos in anchors.items()
        )
        or tuple(numbered[k]["drill"] for k in anchors)
        not in ((0.7, 0.7, 0.6, 0.6), (0.8, 0.8, 0.9, 0.9))
    ):
        return lands, sites, "check shell anchors and locating holes"
    if (
        set(pinmap) != set(numbered)
        or any(pinmap[k] != k for k in signals)
        or [p["x"] for p in lands] != [x for x, _ in sites]
    ):
        return lands, sites, "check USB pin map and pitch"
    v, minus, plus, _, ground = [p["net"] for p in lands]
    if (
        not v
        or not ground
        or v == ground
        or (minus and minus == plus)
        or len({numbered[k]["net"] for k in anchors.keys() | base.keys()}) != 1
    ):
        return lands, sites, "check USB supply, data and shield nets"
    return lands, sites, "consistent"


def inspect(spec, pads, footprint, unit, connectivity, compare, deviations):
    pinmap = {str(p["number"]): p.get("name") for p in unit.get("pins", [])}
    if spec["form"] == "diode":
        lands, sites, circuit = diode(spec, pads, pinmap)
    elif spec["form"] == "dual_row":
        symbol = unit.get("library_id", "").split(":")[-1].upper()
        lands, sites, circuit = dual_row(spec, pads, pinmap, symbol)
    elif spec["form"] == "micro_usb":
        lands, sites, circuit = micro_usb(spec, pads, pinmap)
    else:
        raise ValueError("Unrecognised package form")
    land = compare(lands, sites, spec, deviations, probable_only=True)
    if footprint not in spec["footprints"]:
        land = "alternate footprint"
    comparisons = connectivity.get("comparisons", [])
    if any(c["status"] == "disagree" for c in comparisons):
        circuit = "net conflict"
    elif not pinmap:
        circuit = "missing schematic pins"
    elif not connectivity.get("available") or not any(
        c["status"] == "agree" and c["pin_or_pad_number"] in {p["pin"] for p in lands}
        for c in comparisons
    ):
        circuit = "missing net corroboration"
    return land, circuit
