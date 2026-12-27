from mcp_server.inspection.working import identify
from mcp_server.routing.working import routing
from mcp_server.storage.working import page


def working(identifier: str, net: str, layer: str="", kind: str="", offset: int=0, limit: int=30) -> dict:
    """Inspect an exact, case-sensitive PCB net, in mm. Get segment or arc endpoints, width, layer, arc sweep, vias, drill, pad coordinates and zone counts. Filter kind by segment, arc, via, pad or zone. Geometry is grouped by kind, not traversal order."""
    row,base = identify(identifier)
    report,features = routing(base,details=True)
    if net not in features:
        raise ValueError("Unknown net. Use get_routing to find exact names.")
    if kind not in ("","segment","arc","via","pad","zone"):
        raise ValueError("Unknown feature kind")
    if layer and layer not in report["summary"]["copper_layers"]:
        raise ValueError("Unknown copper layer")
    items = [f for f in features[net] if (not kind or f["kind"]==kind) and
             (not layer or layer in f["layers"] or "*.Cu" in f["layers"])]
    summary = next(n for n in report["nets"] if n["net"]==net)
    return dict(id=row["id"],net_total=summary,method=report["method"],
                selected_length_mm=round(sum(i.get("length_mm",0) for i in items),6), **page(items,offset,limit))
