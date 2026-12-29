"""Conservative discovery rules. Observations describe CAD, never fitted options."""

import re
from collections import defaultdict
from functools import lru_cache

from boards.functional_blocks.catalogue.intake.working import connected
from boards.functional_blocks.catalogue.rails.working import label

PAIRS = {
    "digital/i2c": ("SDA", "SCL"),
    "digital/spi": ("SCK|SCLK", "MISO|MOSI|COPI|CIPO"),
    "digital/uart": ("TX|TXO|TXD", "RX|RXI|RXD"),
    "digital/usb": (r"(?:USB)?D(?:\+|P)", r"(?:USB)?D(?:-|M|N)"),
    "audio/i2s": ("BCLK|BCK", "LRCLK|LRCK|WS"),
    "programming/swd": ("SWCLK|SWDCLK|SWDCK", "SWDIO"),
    "programming/jtag": ("TCK", "TMS", "TDI", "TDO"),
    "industrial/can": ("CANH", "CANL"),
    "industrial/rs485": ("RS485A", "RS485B"),
}


@lru_cache(maxsize=65536)
def signal(net, pattern):
    return any(
        re.fullmatch(
            r"(?:(?:I2C|SPI|UART|USB|I2S)\d*)?(?:" + pattern + r")\d*", s.strip("!")
        )
        for item in str(net).upper().replace("~{", "").replace("}", "").split("/")
        for s in (
            item.replace("_", "").replace("RX-I", "RXI").replace("TX-O", "TXO"),
            *item.split("_"),
        )
    )


def signals(nets, *patterns):
    matches = [{n for n in nets if signal(n, p)} for p in patterns]
    return (
        set.union(*matches)
        if all(matches) and len(set.union(*matches)) >= len(patterns)
        else set()
    )


def facts(c):
    return " ".join(
        str(c.get(f) or "").split(":")[-1] for f in ("value", "symbol", "footprint")
    ).upper()


def collect(d, circuit, title):
    findings = defaultdict(list)
    cs = d["components"]
    groups = {r: b for b in d["blocks"] for r in [b["primary"], *b["supporting"]]}
    conn = {x["ref"]: x for items in circuit["connectors"].values() for x in items}
    nets = {
        r: {p["net"] for p in c["pins"] if connected(p["net"])} for r, c in cs.items()
    }
    touches = defaultdict(set)
    for r, ns in nets.items():
        for n in ns:
            touches[n].add(r)

    def add(path, r, why, focus=None, block=None):
        c = cs.get(r, {})
        pins = sorted(
            [
                [str(p["pin"]), p["net"]]
                for p in c.get("pins", [])
                if connected(p["net"]) and (focus is None or p["net"] in focus)
            ],
            key=lambda a: (len(a[0]), a[0]),
        )
        findings[path].append(
            {
                "ref": r,
                "block": block or groups.get(r, {}).get("id"),
                "value": c.get("value"),
                "footprint": (c.get("footprint") or "").split(":")[-1],
                "pins": pins,
                "basis": why,
            }
        )

    for bid, items in circuit["support"].items():
        for x in items:
            role = x["role"].split()[0].lower()
            add(
                f"component_role/power_supply/{role}_bypass_capacitor",
                x["reference"],
                f"{x['basis'].capitalize()} association with {x['owner']} at {x['supply_pin']} on {x['rail']}",
                block=bid,
            )
    if d.get("project_id", "").startswith("oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_"):
        for r, c in conn.items():
            if (c.get("form"), c.get("contacts"), c.get("rows"), c.get("pitch_mm")) != ("header", 10, "single_row", 2.54):
                continue
            pins = {str(p["pin"]):p["net"] for p in cs[r]["pins"] if connected(p["net"])}
            if set(pins) != {str(i) for i in range(1,11)} or len(set(pins.values()))!=10:
                continue
            if pins["1"] in ("VOUT","BULK_VIN","VREF_VOUT") and pins["10"]=="GND":
                add("connector_standard/expansion/bus_pirate",r,"Bus Pirate hardware with "+pins["1"]+" at 1 and ground at 10. Middle contacts vary by accessory.")
            elif r=="J1" and "KF141" in facts(cs.get("J2",{})):
                pairs = {str(p["pin"]):p["net"] for p in cs["J2"]["pins"]}
                if pairs==pins:
                    add("connector_standard/expansion/bus_pirate",r,"Bus Pirate adapter with ten numbered nets carried straight to J2. No signal names assigned.")
    source_pattern = circuit.get("source_pattern", circuit["pattern"])
    text = title.upper()
    if re.search(r"\bFEATHER\s*WING\b", text):
        add("form_factor/feather/wing", None, "Project name indicates FeatherWing")
    elif (
        re.search(r"\bFEATHER\b", text)
        and not re.search("ADAPTER|FRIEND|SHIELD|BREAKOUT|CARRIER|WING", text)
        and any(b["category_path"].startswith("controller/") for b in d["blocks"])
    ):
        add(
            "form_factor/feather/controller",
            None,
            "Feather project name and controller block",
        )
    for key, pat in [("bonnet", r"\bBONNET\b"), ("hat", r"\bHAT\b")]:
        if re.search(pat, text) and (
            re.search(r"\bPI\b|RASPBERRY|ADAFRUIT", text)
            or any("RASPBERRY" in facts(c) for c in cs.values())
        ):
            add(
                "form_factor/raspberry_pi/" + key,
                None,
                "Project name suggests this format. Check mechanical fit",
            )
    if "MICROMOD" in text.replace(" ", "") or "micromod" in source_pattern:
        for key in ("processor", "carrier"):
            if key.upper() in text or key in source_pattern:
                add(
                    "form_factor/micromod/" + key,
                    None,
                    "MicroMod name or board pattern and " + key + " designation",
                )
    for r in sorted(cs):
        c = cs[r]
        ns = nets[r]
        b = groups.get(r, {})
        path = b.get("category_path", "")
        primary = b.get("primary") == r
        tag = facts(c)
        if d.get('preserve_roles') and path=="connector/i2c/qwiic" and "STEMMA QT" in b["label"].upper():
            tag += " QWIIC STEMMA QT"
        compact = re.sub("[^A-Z0-9]", "", tag)
        header = conn.get(r, {})
        socket = bool(
            header
            or (primary and path.startswith("connector/"))
            or re.match(r"(J|X|CONN?|K)\d", r)
        )
        power = {n for n in ns if label(n) == "supply"}
        ground = {n for n in ns if label(n) == "return"}
        resistor = bool(re.fullmatch(r"R\d+[A-Z]?", r, re.IGNORECASE) and len(ns) == 2)
        if len(ns) >= 2 and (socket or len(c["pins"]) >= 3):
            pairs = {p: signals(ns, *test) for p, test in PAIRS.items()}
            if "RS485" in compact and {"A", "B"} <= ns:
                pairs["industrial/rs485"] = {"A", "B"}
            for key, focus in pairs.items():
                if focus:
                    add(
                        "interface/" + key,
                        r,
                        "Signal names on the same "
                        + ("connector" if socket else "device"),
                        focus,
                    )
            if signals(ns, "UPDI"):
                add(
                    "interface/programming/updi",
                    r,
                    "Named programming net",
                    signals(ns, "UPDI"),
                )
            if socket:
                audio = signals(ns, "AUDIOIN|AUDIOOUT|MICIN|LINEIN|LINEOUT|HPL|HPR")
                if audio:
                    add("interface/audio/analog", r, "Named audio contact", audio)
                count = header.get("contacts") or len({p["pin"] for p in c["pins"]})
                if pairs["digital/i2c"] and len(ns) == 4 and power and ground:
                    for key, pat in [
                        ("qwiic", "QWIIC"),
                        ("stemma_qt", "STEMMA(?:I2C)?QT"),
                        ("easyc", "EASYC"),
                    ]:
                        if re.search(pat, compact):
                            add(
                                "connector_standard/i2c/" + key,
                                r,
                                "Named connector with SDA, SCL, supply and return",
                            )
                if (
                    count == 10
                    and (pairs["programming/swd"] or pairs["programming/jtag"])
                    and (
                        "CORTEX" in tag
                        or (
                            header.get("pitch_mm") == 1.27
                            and header.get("rows") == "dual_row"
                        )
                    )
                ):
                    add(
                        "connector_standard/programming/cortex_debug",
                        r,
                        "Ten contacts and debug signals. Check header orientation",
                    )
                if (
                    signals(ns, "MISO", "MOSI", "SCK|SCLK", "RESET|RST")
                    and ground
                    and count == 6
                    and (
                        "ISP" in tag
                        or "ICSP" in tag
                        or header.get("rows") == "dual_row"
                    )
                ):
                    add(
                        "interface/programming/isp",
                        r,
                        "SPI and reset share a six-position header",
                    )
                    add(
                        "connector_standard/programming/avr_isp",
                        r,
                        "Six positions with SPI, reset and return. Check pin order",
                    )
                if count == 40 and (
                    re.search("RASPBERRY|RPI", compact)
                    or (
                        "raspberry_pi" in source_pattern
                        and header.get("rows") == "dual_row"
                    )
                ):
                    add(
                        "connector_standard/expansion/raspberry_pi_40_pin",
                        r,
                        "Pi identification and 40 contacts",
                    )
                if "ARDUINO" in tag and count >= 24:
                    for model in ("MEGA", "NANO", "UNO"):
                        if model in tag:
                            add(
                                "form_factor/arduino/" + model.lower(),
                                r,
                                "Arduino " + model + " header footprint or symbol",
                            )
                            if model == "UNO":
                                add(
                                    "connector_standard/expansion/arduino_uno",
                                    r,
                                    "Named Uno header banks",
                                )
                            break
                if (
                    "USB" in tag
                    and not re.search(
                        "PLUG|MALE(?!.*FEMALE)|EDGE|CABLE", tag.replace("FEMALE", "")
                    )
                    and ground
                    and (pairs["digital/usb"] or signals(ns, "CC1|CC2"))
                ):
                    add(
                        "component_role/connector/usb/receptacle",
                        r,
                        "USB connector candidate with "
                        + (
                            "data pair"
                            if pairs["digital/usb"]
                            else "configuration channel"
                        ),
                    )
            if pairs["digital/usb"] and ground and re.search("ESD|TVS|USBLC", tag):
                add(
                    "component_role/connector/usb/data_line_protection",
                    r,
                    "Protection device name, data pair and return",
                )
        if (
            primary
            and path.startswith(
                (
                    "power_supply/linear_regulator",
                    "power_supply/switching_converter",
                    "power_supply/charge_pump",
                )
            )
            and len(ns) >= 3
            and re.match(r"(U|IC|REG|VR)\d", r)
        ):
            add(
                "component_role/power_supply/regulating_element",
                r,
                "Primary device in " + path.replace("_", " "),
            )
        if (
            path.startswith("indicator/")
            and re.fullmatch(r"(D|LED)\d+", r)
            and len(ns) == 2
            and ("LED" in tag or r.startswith("LED"))
        ):
            add(
                "component_role/indicator/led",
                r,
                "Two-terminal LED in an indicator circuit",
            )
            for n in sorted(ns - ground - power):
                if len(touches[n]) == 2:
                    other = next(iter(touches[n] - {r}))
                    if re.fullmatch(r"R\d+", other) and len(nets[other]) == 2:
                        add(
                            "component_role/indicator/current_limiting_resistor",
                            other,
                            f"Only {r} and {other} share {n}",
                        )
        if signals(ns, "RESET|RST|NRST|NRESET") and (power or ground) and len(ns) == 2:
            if resistor:
                add(
                    "component_role/programming/reset_bias_resistor",
                    r,
                    "Reset connected to " + min(power or ground),
                )
            elif re.search("SWITCH|TACT|BTN|BUTTON|SW_PUSH", tag) or r.startswith("SW"):
                add(
                    "component_role/programming/reset_switch",
                    r,
                    "Switch connects reset to " + min(power or ground),
                )
        if (
            resistor
            and signals(ns, "CC1|CC2|USBCC")
            and (power or ground)
            and any(
                "USB" in facts(cs[o]) for n in ns - power - ground for o in touches[n]
            )
        ):
            add(
                "component_role/connector/usb/cc_termination_resistor",
                r,
                "USB configuration channel connected to " + min(power or ground),
            )
        if signals(ns, "SDA|SCL") and resistor:
            rail = sorted(power)
            why = "Direct pull-up to " + rail[0] if rail else ""
            if not why and "pullup" in path:
                for o in b.get("supporting", []):
                    supply = sorted(n for n in nets[o] if label(n) == "supply")
                    if (
                        supply
                        and (nets[o] & ns) - signals(ns, "SDA|SCL")
                        and re.search("JUMP|BRIDGE", facts(cs[o]))
                    ):
                        why = f"Optional via {o} to {supply[0]}. Jumper state unknown"
                        break
            if why:
                add("component_role/communication/i2c/bus_pull_up_resistor", r, why)
        if (
            (power or ground)
            and (re.search("JUMP|BRIDGE", tag) or r.startswith("SJ"))
            and (
                signals(ns, "ADDR|ADR|ADDRESS")
                or ("address" in path and signals(ns, "A0|A1|A2|SDO"))
            )
        ):
            add(
                "component_role/communication/i2c/address_strap",
                r,
                "Address selector candidate. Verify input function and jumper state",
            )
    if "interface/digital/i2c" not in findings:
        findings.pop("component_role/communication/i2c/address_strap", None)
    return dict(findings)
