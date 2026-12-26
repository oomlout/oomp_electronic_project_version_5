"""Keep actual pad numbers and net names. Roles are explicitly inferred or reviewed."""
import re
from boards.cad.features.working import sew_contact
from boards.cad.connectors.pi.working import layout as pi_layout, pad_side


# Vendor libraries sometimes give X references to fitted ICs, chip antennas,
# relays and castellated radio modules. Count all lands, including exposed pads.
_X_DEVICES = {
    "ESP-12":16, "WROOM32":39, "ESP32-MINI-1":63, "ATWINC1500_MR210PA":29,
    "LTR390":6, "VEML7700":4, "LPS28":7, "LTR-329":4, "HTU31D":7, "SGP30":7,
    "SHTC3":5, "SHT4X":4, "ENS160":9, "MS8607":8, "RELAY_EE2_NOLATCH":8,
    "RELAY_EE2_LATCH":10, "ANT_2500AT44M0400":2, "ANT_2450AT18B100":2,
    "SO16":16, "SOT23-6":6, "HLGA-6L":6, "SC70-5":5, "DFN10_3X3MM":11,
    "WSON8":9, "WSON-6":6, "WLP-4":4,
}


# Numbered mating contacts and the two separate SMT retaining tabs.
_TABS = {
    "JST_SH4": (4,"MT"), "JSTPH2": (2,"NC"), "JSTPH3": (3,"NC"),
    "JST04_1MM_RA": (4,"NC"), "JST-4-SMD-1.25MM-LOCKING": (4,"NC"),
    "JST-6-SMD-VERT-1.0MM": (6,"P$"), "EINK_24PIN": (24,"SPRT"),
    "FPC_CONN_1MM_DUAL_4P_MT": (4,"MT"),
}


def _retaining_tabs(fp):
    package = fp.get("library_id","").rsplit(":",1)[-1].upper()
    # Only omit unconnected lugs on these variants. Some designs wire them.
    if package in {"USB_A-UGO4DD","JST-2-SMD","1X04_1MM_RA"}:
        if package=="USB_A-UGO4DD":
            contacts, tabs, kind = {"GND","D+","D-","VBUS"}, {"MNT1","MNT2"}, "thru_hole"
        else:
            contacts = {"1","2"} if package=="JST-2-SMD" else {"1","2","3","4"}
            tabs, kind = {"NC1","NC2"}, "smd"
        lands = [p for p in fp["pads"] if p.get("number") or p.get("type")!="np_thru_hole" or p.get("net")]
        if (len(lands)==len(contacts|tabs) and {p.get("number") for p in lands}==contacts|tabs
                and all(p.get("type")==kind for p in lands)
                and not any(p.get("net") for p in lands if p["number"] in tabs)):
            return tabs
        return set()
    if package in {"4UCONN_20329_SLIM","4UCONN_20329_V2","SHOU_MICROXNJ073"}:
        contacts = {"D+","D-","ID","VBUS","GND"}
        bases = {"BASE@1","BASE@2"}
        supports = {f"SPRT@{i}" for i in range(1,5)}
        lands = [p for p in fp["pads"] if p.get("number") or p.get("type")!="np_thru_hole" or p.get("net")]
        pads = {p.get("number"):p for p in lands}
        if (set(pads)==contacts|bases|supports and len(lands)==len(pads)
                and all(pads[n].get("type")=="thru_hole" for n in supports)
                and all(pads[n].get("type")=="smd" for n in contacts|bases)
                and pads["GND"].get("net")
                and all(pads[n].get("net")==pads["GND"]["net"] for n in supports|bases)):
            return supports|bases
        return set()
    pattern = _TABS.get(package)
    if not pattern:
        return set()
    count,prefix = pattern
    pads = fp["pads"]
    tabs = {prefix+"1",prefix+"2"}
    numbers = {str(i+1) for i in range(count)}
    if (len(pads)==count+2 and {p["number"] for p in pads}==numbers|tabs
            and all(p.get("type")=="smd" for p in pads)):
        return tabs
    return set()


def connector(fp, match, overrides):
    ref = fp["reference"]
    config = overrides.get(ref,{})
    if "include" in config:
        return config["include"]
    if sew_contact(fp):
        return True
    if match.get("board_feature") and match.get("status")=="not_applicable":
        return False
    if pi_layout(fp) is not None:
        return True
    package = fp["library_id"].rsplit(":",1)[-1].upper()
    if (re.match(r"^X\d",ref,re.I) and _X_DEVICES.get(package)==len(fp.get("pads",[]))
            and all(p.get("type")=="smd" for p in fp["pads"])):
        return False
    if re.match(r"^(?:XTAL|CRYSTAL|(?:(?:PV|[PVW])?QFN|SOIC|TSSOP|MSOP|[LT]?QFP|BGA)[_-]?\d)",package):
        return False
    if package in {"DUEMILANOVE_VIAS","DUEMILANOVE_SHIELD","UNO_R3_SHIELD","UNO_R3_SHIELD_NOLABELS",
                   "RASBERRYPI_SHIELD","RASPBERRYPI_SHIELD","MICROBIT_EDGE",
                   "FPC_CONN_1MM_DUAL_4P","FPC_CONN_1MM_DUAL_4P_MT"}:
        return True
    identity = " ".join([fp["library_id"],fp["value"],match.get("oomp_id") or ""])
    if "fiducial" in identity.casefold():
        return False
    if (match.get("status")=="not_applicable"
            and re.match(r"^sj(?:[_-]|$)",fp["library_id"].split(":")[-1],re.I)):
        return False
    if re.search(r"jumper|solder.?bridge|test.?point|mounting.?hole|solder.?jumper",identity,re.I):
        return False
    return bool(re.match(r"^(?:J|JP|CON|CN|P|X|SV|USB|HDR|QWIIC|ICSP)\d",ref,re.I) or
                re.search(r"connector|header|terminal.?block|jst|stemma|qwiic|usb[_ -]?[abc]|pin.?socket|(?:^|:)[12]x\d\d",identity,re.I))


def describe(name):
    signal = name.upper().split("/")[-1]
    if signal in ("GND","VSS","AGND","DGND","PGND"):
        return "Ground reference"
    if re.fullmatch(r"\+?(?:\d+V\d*|VCC|VIN|VOUT|VDD|VBUS|VBAT|3V3|RAW)", signal):
        return "Supply rail, verify voltage and direction"
    for token, text in (("SDA","I2C data"),("SCL","I2C clock"),("MOSI","SPI controller data out"),
                        ("MISO","SPI controller data in"),("SCK","Serial clock"),("CS","Chip select"),
                        ("TX","Serial transmit"),("RX","Serial receive"),("RST","Reset"),
                        ("RESET","Reset"),("EN","Enable"),("INT","Interrupt")):
        if token in re.split(r"[^A-Z0-9]+",signal):
            return text + " (inferred)"
    if not name or signal.startswith("UNCONNECTED"):
        return "No named connection in PCB"
    return "PCB net, function unverified"


def pin_rows(fp, overrides):
    ref = fp["reference"]
    manual = overrides.get(ref,{}).get("pins",{})
    tabs = _retaining_tabs(fp) | (pi_layout(fp) or set())
    for pad in fp["pads"]:
        if pad.get("is_mounting_hole") or not pad["number"]:
            continue
        pin = str(pad["number"])
        if pin in tabs and pin not in manual:
            continue
        note = manual.get(pin, {})
        name = note.get("name") or pad["net"] or pad.get("pin_function") or ""
        yield dict(reference=ref, pin=pin, name=name or "—", net=pad["net"] or "",
                   description=note.get("description") or describe(name),
                   side=pad_side(fp,pad), x=pad["position"]["x"], y=pad["position"]["y"])
