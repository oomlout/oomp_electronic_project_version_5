from mcp_server.inspection.working import identify
from mcp_server.routing.working import routing
from mcp_server.storage.working import page


def working(identifier: str, reference: str, pin: str="", offset: int=0, limit: int=25) -> dict:
    """Look up any IC, connector or passive by exact reference and optional pad number. Returns pad positions and the other terminals assigned to each net. Net assignment does not prove electrical continuity."""
    row,base = identify(identifier)
    report,features = routing(base,details=True)
    rows = []
    for net, items in features.items():
        pads = [f for f in items if f["kind"]=="pad"]
        for pad in pads:
            if pad["reference"].casefold()!=reference.casefold() or (pin and pad["number"]!=pin):
                continue
            peers = [p["reference"]+"."+p["number"] for p in pads if p is not pad] if net else []
            rows.append(dict(pad=pad,other_terminals=peers[:30],peer_count=len(peers)))
    return dict(id=row["id"],coordinates="KiCad board mm, Y down",**page(rows,offset,limit))
