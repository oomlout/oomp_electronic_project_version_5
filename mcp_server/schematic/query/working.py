"""Look up electrical evidence using exact KiCad identifiers, preserving unassigned pins."""
from collections import defaultdict
from mcp_server.inspection.working import identify
from mcp_server.schematic.working import load
from mcp_server.storage.working import page


def lookup(identifier):
    row, base = identify(identifier)
    report, _ = load(base)
    return report


def header(report):
    return {"id": report["board_id"], "source_sha256": report["source_sha256"],
            "source": report["source"], "scope": report.get("scope","project"), "warnings": report["warnings"]}


def sheets(report):
    result = []
    for s in report["sheets"]:
        row = {k:v for k,v in s.items() if k not in ("notes","labels")}
        row.update(label_count=len(s["labels"]), note_count=len(s["notes"]),
                   image_uri=f"oomp-project://schematic/{report['board_id']}/{s['page']}")
        result.append(row)
    return result


def sheet_at(report, number):
    if not 1 <= number <= len(report["sheets"]):
        raise ValueError(f"Use a page between 1 and {len(report['sheets'])}")
    return report["sheets"][number-1]


def component(report, reference):
    matches = [s for s in report["symbols"] if s["reference"].casefold()==reference.casefold()]
    if len(matches)!=1:
        raise ValueError("Expected one exact schematic reference. Check get_schematic_symbols.")
    return matches[0]


def brief(symbol):
    return {k:symbol[k] for k in ("reference","value","symbol","footprint","sheet","pages","flags")}


def networks(report):
    result = defaultdict(list)
    for s in report["symbols"]:
        for pin in s["pins"]:
            if pin["net"] is not None:
                result[pin["net"]].append(dict(reference=s["reference"], value=s["value"],
                                                pages=s["pages"], **pin))
    return result


def net_info(report, net):
    for row in report["nets"]:
        if row["net"]==net:
            return row
    raise ValueError("Unknown schematic net. Use get_schematic for exact names.")


def overview(report, net_query, sheet, offset, limit):
    visible = None
    if sheet:
        sheet_at(report,sheet)
        visible = {p["net"] for s in report["symbols"] if sheet in s["pages"] for p in s["pins"]}
    filtered = [n for n in report["nets"] if net_query.casefold() in n["net"].casefold()
                and (visible is None or n["net"] in visible)]
    filtered.sort(key=lambda n:(-n["terminals"], n["net"]))
    return dict(**header(report), available=True, exporter=report["exporter"], counts=report["counts"],
                sheets=sheets(report), **page(filtered,offset,limit),
                note="Items are electrical nets exported by KiCad. Counts include single-terminal nets. "
                     "Symbols are netlist components, including excluded mechanical items when exported. "
                     "Sheet filters use component placements. A single terminal does not prove a fault.")


def symbols(report, reference, query, sheet, pin, offset, limit):
    if sheet:
        sheet_at(report,sheet)
    if reference:
        s = component(report,reference)
        if sheet and sheet not in s["pages"]:
            raise ValueError("Component does not appear on this sheet")
        pins = [p for p in s["pins"] if (not pin or pin==p["pin"]) and
                (not query or any(query.casefold() in str(p.get(k) or "").casefold()
                                  for k in ("name","function","electrical_type","net")))]
        return dict(**header(report), component=brief(s), fields=s["fields"], placements=s["placements"],
                    **page(pins,offset,limit), note="Items are pins. A null net means no assignment in this export.")
    if pin:
        raise ValueError("Supply a reference when selecting an exact pin")
    rows = []
    for s in report["symbols"]:
        if sheet and sheet not in s["pages"]:
            continue
        terms = [s["reference"],s["value"],s["symbol"],s["footprint"]]
        terms.extend(p.get("name","") for p in s["pins"])
        if query and not any(query.casefold() in term.casefold() for term in terms):
            continue
        rows.append(dict(**brief(s),pin_count=len(s["pins"])))
    return dict(**header(report), **page(rows,offset,limit),note="Pass a reference to list its pins.")


def circuit(report, reference, pin, offset, limit):
    device = component(report, reference)
    links = networks(report)
    parts = {s["reference"]:s for s in report["symbols"]}
    rows = []
    for terminal in device["pins"]:
        if pin and terminal["pin"]!=pin:
            continue
        group = links.get(terminal["net"],[])
        peers = [t for t in group if t["reference"]!=device["reference"] or t["pin"]!=terminal["pin"]]
        # On a busy rail, prefer two-terminal parts whose other endpoint is informative.
        peers.sort(key=lambda t:(len(parts[t["reference"]]["pins"])!=2,t["reference"],t["pin"]))
        adjacent = []
        for t in peers[:12]:
            other = parts[t["reference"]]["pins"]
            to = [p["net"] for p in other if p["pin"]!=t["pin"] and p["net"] is not None]
            adjacent.append(dict(**t, other_net=to[0] if len(other)==2 and len(to)==1 else None))
        rows.append(dict(**terminal, peer_count=len(peers), peers=adjacent))
    if pin and not rows:
        raise ValueError("Unknown symbol pin")
    return dict(**header(report), component=brief(device), **page(rows,offset,limit,25),
                note="Up to 12 peers per pin, two-terminal parts first. other_net is the opposite terminal "
                     "of a two-pin part, not a claim of conduction. Use get_schematic_net for all peers.")
