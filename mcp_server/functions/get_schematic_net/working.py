from mcp_server.schematic.query.working import header, lookup, networks, net_info
from mcp_server.storage.working import page


def working(identifier: str, net: str, offset: int=0, limit: int=40) -> dict:
    """Trace one exact logical net across sheets. Return symbol references, values, pin numbers, pin functions and electrical types. Obtain exact names from get_schematic."""
    report = lookup(identifier)
    info = net_info(report,net)
    pins = networks(report)[net]
    return dict(**header(report), network=info, pages=sorted({n for p in pins for n in p["pages"]}),
                **page(pins,offset,limit))
