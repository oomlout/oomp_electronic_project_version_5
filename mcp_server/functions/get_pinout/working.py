from mcp_server.catalog.working import definition, resolve
from mcp_server.storage.working import page


def working(identifier: str, reference: str="", pin: str="", offset: int=0, limit: int=30) -> dict:
    """Return inferred connector contacts and nets. Coordinates are relative to the outline origin. Use get_net_route for absolute KiCad coordinates."""
    key = resolve(identifier)["id"]
    cad = definition(key).get("cad",{})
    rows = [p for p in cad.get("pins",[]) if (not reference or p["reference"].casefold()==reference.casefold())
            and (not pin or p["pin"]==pin)]
    return dict(id=key,origin_mm=cad.get("origin"),coordinates=cad.get("coordinates"),
                note="Check inferred connector functions and shield tabs against actual hardware.",**page(rows,offset,limit))
