from mcp_server.schematic.query.working import lookup, header, sheet_at, sheets
from mcp_server.storage.working import page


def working(identifier: str, sheet: int=1, query: str="", kind: str="", offset: int=0, limit: int=30) -> dict:
    """Read labels, notes, buses, wire and junction counts, no-connect marks and paper coordinates for one 1-based page. Optional kind is note, label, global_label or hierarchical_label."""
    report = lookup(identifier)
    s = sheet_at(report,sheet)
    if kind not in ("","note","label","global_label","hierarchical_label"):
        raise ValueError("Unknown annotation kind")
    rows = [dict(kind="note",**n) for n in s["notes"]] + s["labels"]
    rows = [r for r in rows if (not kind or r["kind"]==kind) and query.casefold() in r["text"].casefold()]
    return dict(**header(report), sheet=sheets(report)[sheet-1], **page(rows,offset,limit),
                note="Coordinates in mm from top left. Printed labels may differ from exported net names.")
