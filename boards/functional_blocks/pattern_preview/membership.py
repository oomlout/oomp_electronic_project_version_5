from pathlib import Path

import yaml


RULES = yaml.safe_load(
    Path(__file__).with_name("patterns.yaml").read_text(encoding="utf8")
)["patterns"]


def evaluate(rule, blocks, evidence):
    """Return every requirement, including missing or unsupported roles."""
    checks = {}
    for role, prefix in rule["requires"].items():
        refs = evidence.get(role, [])
        path = ["functional_block", *prefix.split("/")]
        valid = refs and all(
            ref in blocks and blocks[ref]["design_path"][: len(path)] == path
            for ref in refs
        )
        checks[role] = refs if valid else []
    return {
        "name": rule["name"],
        "path": rule["path"],
        "checks": checks,
        "qualifies": bool(checks) and all(checks.values()),
    }


def examples(data):
    """Bind roles to the three reviewed examples only. Unknown evidence stays open."""
    blocks = {b["id"]: b for b in data["blocks"]}
    owner = {
        r: b["id"] for b in blocks.values() for r in [b["primary"], *b["supporting"]]
    }
    pins = {
        (r, p["pin"]): p["net"]
        for r, c in data["components"].items()
        for p in c["pins"]
    }

    def connected(a, b, expected=None):
        net = pins.get(a)
        return (
            net
            and not net.startswith("unconnected-")
            and net == pins.get(b)
            and (expected is None or net == expected)
        )

    def bind(role, *refs):
        evidence[role] = list(dict.fromkeys(owner[ref] for ref in refs))

    k = data["short"]
    evidence = {}
    if k in ("9cb623", "178a0c"):
        single = k == "9cb623"
        pixel = "U1" if single else "LED1"
        bind("addressable_pixel", pixel)
        if connected(("JP1", "2" if single else "1"), (pixel, "4" if single else "DI")):
            bind("external_pixel_command", "JP1")
        if (
            single
            and connected(("JP1", "3"), (pixel, "1"), "VCC")
            and connected(("JP1", "1"), (pixel, "3"), "GND")
        ):
            bind("pixel_supply_and_return", "JP1")
        if not single and all(
            connected(("JP3", "1"), (f"LED{i}", "VDD"), "VDD")
            and connected(("JP4", "1"), (f"LED{i}", "VSS"), "GND")
            for i in range(1, 13)
        ):
            bind("pixel_supply_and_return", "JP3", "JP4")
    elif k == "5fe10d":
        bind("addressable_pixel", "LED1")
        if connected(("JP3", "5"), ("LED1", "2"), "3.3V") and connected(
            ("JP3", "6"), ("LED1", "4"), "GND"
        ):
            bind("pixel_supply_and_return", "JP3")
        bind("microcontroller", "IC1")
        if connected(("B2", "B"), ("R2", "1")) and connected(
            ("R2", "2"), ("IC1", "14"), "D+"
        ):
            bind("programming_access", "B2")
        if connected(("JP1", "1"), ("IC1", "11")) and connected(
            ("JP3", "2"), ("IC1", "6")
        ):
            bind("exposed_io", "JP1", "JP3")
        if (
            data["components"]["X6"]["value"] == "USB TYPE C"
            and connected(("X6", "A6"), ("IC1", "14"), "D+")
            and connected(("X6", "A7"), ("IC1", "15"), "D-")
        ):
            bind("usb_c_data", "X6")
    return [evaluate(rule, blocks, evidence) for rule in RULES]
