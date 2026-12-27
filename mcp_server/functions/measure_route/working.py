from mcp_server.inspection.working import identify
from mcp_server.path.working import path
from mcp_server.routing.working import routing


def working(identifier: str, net: str, from_ref: str, from_pad: str, to_ref: str, to_pad: str,
            offset: int=0, limit: int=50) -> dict:
    """Measure an explicit point-to-point route between two pad centres on the same named net, excluding branches and vertical distance. Returns ordered steps or unresolved if the endpoint graph is insufficient. Not a connectivity test."""
    row,base = identify(identifier)
    report,features = routing(base,details=True)
    if not net or net not in features:
        raise ValueError("Choose one exact, named net")
    source,target = (from_ref,from_pad),(to_ref,to_pad)
    return dict(id=row["id"],net=net,source=source,target=target,pcb_sha256=report["pcb_sha256"],
                **path(features[net],source,target,offset,limit))
