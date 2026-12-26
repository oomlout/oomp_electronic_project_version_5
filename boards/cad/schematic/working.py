"""Turn KiCad's project netlist and sheet sources into inspectable design evidence."""
from collections import Counter, defaultdict
from pathlib import PurePosixPath
import xml.etree.ElementTree as ET

from kicad_agents import sexpr as sx


def sheet_details(data):
    root = sx.loads(data.decode("utf-8-sig"))
    if sx.tag(root) != "kicad_sch":
        raise ValueError("Expected a KiCad schematic")
    labels, notes, placements = [], [], {}
    counts = Counter(sx.tag(item) for item in root[1:])
    for item in root[1:]:
        tag = sx.tag(item)
        if tag not in {"symbol","text","text_box","label","global_label","hierarchical_label"}:
            continue
        position = [float(v) for v in sx.values(item, "at")[:2]]
        if tag == "symbol":
            properties = {p[1]:p[2] for p in sx.children(item,"property") if len(p)>2}
            placements[sx.value(item,"uuid")] = dict(at_mm=position,unit=sx.value(item,"unit","1"),
                reference=properties.get("Reference",""),value=properties.get("Value",""))
        elif tag in ("text","text_box"):
            notes.append(dict(text=item[1],at_mm=position))
        else:
            labels.append(dict(text=item[1],kind=tag,at_mm=position))
    return dict(labels=labels, notes=notes, wires=counts["wire"], buses=counts["bus"],
                junctions=counts["junction"], no_connect_marks=counts["no_connect"],
                placed_units=counts["symbol"], paper=sx.values(root,"paper")), placements


def parse(xml, files):
    root = ET.fromstring(xml)
    if root.tag != "export":
        raise ValueError("Expected a KiCad XML netlist")
    sheets, warnings = [], []
    positions = defaultdict(list)
    for index, node in enumerate(root.findall("design/sheet"), 1):
        filename = node.findtext("title_block/source","").replace("\\","/")
        if filename not in files:
            matches = [name for name in files if PurePosixPath(name).name==PurePosixPath(filename).name]
            if len(matches)==1:
                filename = matches[0]
        sheet = dict(page=index, number=node.get("number"), name=node.get("name"),
                     title=node.findtext("title_block/title",""), source=filename,
                     labels=[], notes=[], no_connect_marks=None)
        if filename in files:
            try:
                summary, placements = sheet_details(files[filename])
                sheet.update(summary)
                for uid, placement in placements.items():
                    positions[uid].append(dict(page=index, **placement))
            except (ValueError, IndexError, TypeError) as exc:
                warnings.append(f"Page {index} annotations unavailable: {exc}")
        else:
            warnings.append(f"Page {index} source file not identified")
        sheets.append(sheet)
    if not sheets:
        raise ValueError("No sheets in KiCad export")
    unlisted = [name for name in files if name.endswith(".kicad_sch")
                and name not in {s["source"] for s in sheets}]
    if unlisted:
        warnings.append("Files outside exported hierarchy: "+", ".join(unlisted))

    library = {}
    for part in root.findall("libparts/libpart"):
        library[part.get("lib"),part.get("part")] = {
            pin.get("num"): (pin.get("name",""),pin.get("type","")) for pin in part.findall("pins/pin")}
    nodes = defaultdict(list)
    nets = []
    for network in root.findall("nets/net"):
        name = network.get("name","")
        links = network.findall("node")
        nets.append(dict(net=name, net_class=network.get("class",""), terminals=len(links),
                         generated_unconnected=name.startswith("unconnected-(")))
        for link in links:
            nodes[link.get("ref")].append(dict(pin=link.get("pin",""),net=name,
                function=link.get("pinfunction",""), electrical_type=link.get("pintype","")))

    symbols = []
    for comp in root.findall("components/comp"):
        ref = comp.get("ref")
        lib = comp.find("libsource")
        part = (lib.get("lib",""),lib.get("part","")) if lib is not None else ("","")
        fields = {f.get("name"):f.text for f in comp.findall("fields/field") if f.text}
        flags = [p.get("name") for p in comp.findall("property")
                 if p.get("name") in ("dnp","exclude_from_bom","exclude_from_board")]
        library_pins = library.get(part,{})
        units = {p.get("num"):u.get("name") for u in comp.findall("units/unit") for p in u.findall("pins/pin")}
        paths = comp.find("sheetpath")
        sheet_path = paths.get("names") if paths is not None else None
        pages = [s["page"] for s in sheets if s["name"]==sheet_path]
        locations = []
        for uid in (comp.findtext("tstamps") or "").split():
            possible = positions.get(uid,[])
            locations.extend(p for p in possible if len(possible)==1 or p["page"] in pages)
        pins = nodes.pop(ref,[])
        assigned = {p["pin"] for p in pins}
        for number in library_pins:
            if number not in assigned:
                pins.append(dict(pin=number,net=None,function="",electrical_type=""))
        for p in pins:
            label,kind = library_pins.get(p["pin"],("",""))
            p.update(name=label or p["function"],unit=units.get(p["pin"]))
            p["electrical_type"] = p["electrical_type"] or kind
        symbols.append(dict(reference=ref, value=comp.findtext("value",""), symbol=":".join(part),
            footprint=comp.findtext("footprint",""), fields=fields, flags=flags, sheet=sheet_path,
            pages=sorted(set(pages+[p["page"] for p in locations])), placements=locations, pins=pins))
    if nodes:
        warnings.append("Terminals without component metadata: "+", ".join(nodes))
        for ref, pins in nodes.items():
            symbols.append(dict(reference=ref, value="", symbol="", footprint="",fields={},flags=[],
                                sheet=None,pages=[],placements=[],pins=pins))
    return dict(exporter=root.findtext("design/tool"), sheets=sheets, symbols=symbols, nets=nets,
                warnings=warnings, counts=dict(sheets=len(sheets),symbols=len(symbols),nets=len(nets),
                terminals=sum(n["terminals"] for n in nets),
                labels=sum(len(s["labels"]) for s in sheets),
                single_terminal_nets=sum(n["terminals"]==1 for n in nets),
                generated_unconnected=sum(n["generated_unconnected"] for n in nets)))
