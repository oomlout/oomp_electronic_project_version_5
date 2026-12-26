"""Trace 28-position FeatherWing headers in a pinned Eagle pair. Read only."""
import argparse
import json
from math import cos, sin, radians
import re
import xml.etree.ElementTree as ET


def one(nodes, context):
    if len(nodes) != 1:
        raise ValueError(f"Expected one {context}, found {len(nodes)}")
    return nodes[0]


def named(root, path, name):
    return one([node for node in root.findall(path) if node.get("name")==name], name)


def placed_xy(element, node):
    rotation = element.get("rot", "R0")
    angle = radians(float(rotation.split("R")[-1]))
    x = float(node.get("x"))
    y = float(node.get("y"))
    # Eagle reflects the rotated X coordinate. MR90 and MR270 expose the order.
    dx = x*cos(angle)-y*sin(angle)
    if "M" in rotation:
        dx = -dx
    return float(element.get("x"))+dx, float(element.get("y"))+x*sin(angle)+y*cos(angle)


def positions(board, element):
    library = named(board, ".//board/libraries/library", element.get("library"))
    package = named(library, "packages/package", element.get("package"))
    for node in package:
        if node.tag not in ("pad", "smd"):
            continue
        yield node.get("name"), tuple(round(v,3) for v in placed_xy(element, node))


def trace(board, sheet, reference):
    elements = board.findall(".//board/elements/element")
    header = named(board, ".//board/elements/element", reference)
    part = named(sheet, ".//schematic/parts/part", reference)
    library = named(sheet, ".//schematic/libraries/library", part.get("library"))
    deviceset = named(library, "devicesets/deviceset", part.get("deviceset"))
    device = named(deviceset, "devices/device", part.get("device"))
    package = header.get("package")
    dual = package in {"FEATHERWING_SMT2","FEATHERWING_SMT_NOHOLES"}
    supported = {"FEATHERWING":{"FEATHERWING","FEATHERWING_NODIM","FEATHERWING_DIM",
                                "FEATHERWING_SMT2","FEATHERWING_SMT_NOHOLES"},
                 "MICROSHIELD":{"MICROSHIELD_DIM","MICROSHIELD"}}
    if (device.get("package") != package or part.get("library") != header.get("library")
            or package not in supported.get(part.get("deviceset"),set())):
        raise ValueError("Review header library and device separately")
    pins = device.findall("connects/connect")
    mapping = {}
    suffix = None
    for p in pins:
        names = p.get("pad","").split()
        if dual:
            permitted = ("'","B") if package=="FEATHERWING_SMT_NOHOLES" else ("'",)
            if not suffix and len(names)==2:
                suffix = sorted(names)[1][-1]
            if suffix not in permitted or len(names)!=2 or sorted(names)[1]!=sorted(names)[0]+suffix:
                raise ValueError("Expected a numbered land and its matching partner")
        elif len(names)!=1:
            raise ValueError("Expected one land per through-hole signal")
        mapping.update(dict.fromkeys(names,p.get("pin")))
    lands = list(positions(board, header))
    expected = {str(i+1) for i in range(28)}
    anchors = {"P$1","P$2"}
    if dual:
        if not suffix:
            raise ValueError("Dual header missing paired contacts")
        expected |= {pad+suffix for pad in expected}
        anchors = set()
        pcb_library = named(board,".//board/libraries/library",header.get("library"))
        footprint = named(pcb_library,"packages/package",package)
        if len(footprint.findall("smd"))!=56:
            raise ValueError("Expected 56 surface lands on the dual header")
    count = len(expected)+len(anchors)
    if (len(pins)!=28 or set(mapping)!=expected or len(set(mapping.values()))!=28
            or len(lands)!=count or {n for n,xy in lands}!=expected|anchors
            or len({xy for n,xy in lands})!=count):
        raise ValueError("Expected 28 distinct mapped signals and the specified physical lands")
    coords = dict(lands)
    other = {}
    for item in elements:
        if item is header:
            continue
        for number,xy in positions(board,item):
            other.setdefault(xy,[]).append([item.get("name"),number])
    signals = {}
    for net in board.findall(".//board/signals/signal"):
        # Eagle can repeat the same ground contact within one signal.
        contacts = {(p.get("element"),p.get("pad")) for p in net.findall("contactref")}
        for ref, pad in contacts:
            if ref != reference:
                continue
            if pad not in expected or pad in signals:
                raise ValueError(f"Unexpected or repeated contact {ref}.{pad}")
            signals[pad] = (net.get("name"), sorted(contacts-{(ref,pad)}))
    drawn = {}
    for net in sheet.findall(".//schematic/sheets/sheet/nets/net"):
        for p in net.findall("segment/pinref"):
            if p.get("part") != reference:
                continue
            pin = p.get("pin")
            if pin not in mapping.values() or drawn.setdefault(pin,net.get("name"))!=net.get("name"):
                raise ValueError(f"Unexpected or conflicting symbol pin {pin}")
    result = []
    for pad in sorted(expected,key=lambda n:(int(n.rstrip("'B")),n)):
        pin = mapping[pad]
        net, peers = signals.get(pad,(None,[]))
        if net != drawn.get(pin):
            raise ValueError(f"Check board and schematic nets at {reference}.{pad}: {net} / {drawn.get(pin)}")
        if dual:
            peers=[(r,p) for r,p in peers if r!=reference or mapping[p]!=pin]
        result.append(dict(pad=pad, pin=pin, net=net, contacts=peers, xy=coords[pad],
                           coincident=other.get(coords[pad],[])))
    return result


def draft(rows):
    """Describe only verified board connections, keeping the vendor's host pin names."""
    pins = {}
    for row in rows:
        pad, symbol, net = row["pad"], row["pin"], row["net"]
        if row["coincident"]:
            raise ValueError(f"Review coincident pads at {pad} before adding host rows")
        label = symbol.removeprefix("GPIO")
        if label.isdigit():
            label = "D"+label
        if label=="3V":
            label="3V3"
        if symbol=="NC" and net:
            label="RESERVED"
        # The two surface lands of one pin are not a downstream device.
        peers = row["contacts"]
        if not net:
            description="No connection on this board"
        elif symbol=="NC" and net in {"GND","D4"}:
            label=net
            description="Grounded host position" if net=="GND" else "Host position wired to D4"
        elif not peers:
            description="No other contact on this net"
        elif re.fullmatch(r"N\$\d+|[A-Z]",net):
            description="Also routed to "+", ".join(f"{r}.{p}" for r,p in peers[:2])
        else:
            description={"GND":"Ground return","3.3V":"3.3 V rail","+3V3":"3.3 V rail",
                         "3V":"3 V rail","SDA":"I2C data","SCL":"I2C clock",
                         "MISO":"SPI data to host","MOSI":"SPI data from host",
                         "SCLK":"SPI clock","SCK":"SPI clock","VBAT":"Feather battery rail",
                         "VBUS":"USB supply","USB":"USB supply","!RESET":"Feather reset",
                         "EN":"Regulator enable","RESET":"Feather reset",
                         "AREF":"Analog reference"}.get(net,"Board net "+net)
        pins[pad]=dict(name=label,description=description)
    return dict(include=True,pins=pins)


def inspect(key, reference):
    from boards.ingestion.publish.working import candidates, verified_input
    commit = dict(candidates()).get(key)
    if not commit or not re.fullmatch(r"oomp_project_github_[a-z0-9_]+", key):
        raise ValueError("Expected a board with a source receipt")
    path, record = verified_input(key,commit)
    if record["source"]["format"]!="eagle":
        raise ValueError("Expected an Eagle design")
    original = path.parent/"original"
    rows = trace(ET.parse(original/"working.brd"), ET.parse(original/"working.sch"), reference)
    return dict(id=key, commit=commit, reference=reference, rows=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id")
    parser.add_argument("reference", nargs="?", default="MS1")
    parser.add_argument("--draft",action="store_true",help="Include pin descriptions for review without editing YAML")
    args = parser.parse_args()
    report=inspect(args.id,args.reference)
    if args.draft:
        report["connector_overrides"]={args.reference:draft(report["rows"])}
    print(json.dumps(report,indent=2))
