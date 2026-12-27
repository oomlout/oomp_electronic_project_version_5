from mcp_server.inspection.working import identify
from mcp_server.routing.working import routing
from mcp_server.storage.working import page


def working(identifier: str, net_query: str="", layer: str="", offset: int=0, limit: int=25) -> dict:
    """List nets longest first with trace lengths, layers, widths, vias and pad counts. Filter by net substring and exact routed layer. Board totals are unfiltered. An empty net name groups unassigned copper."""
    row,base = identify(identifier)
    report,_ = routing(base)
    if layer and layer not in report["summary"]["copper_layers"]:
        raise ValueError("Unknown copper layer")
    nets = [n for n in report["nets"] if net_query.casefold() in n["net"].casefold()
            and (not layer or layer in n["layers_mm"])]
    return dict(id=row["id"],source=report["source"],pcb_sha256=report["pcb_sha256"],summary=report["summary"],
                method=report["method"],warnings=report["warnings"],**page(nets,offset,limit))
