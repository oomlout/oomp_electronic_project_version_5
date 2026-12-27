from mcp_server.inspection.working import identify
from mcp_server.schematic.working import load
from mcp_server.schematic.compare.working import comparison


def working(identifier: str, net: str="", differences_only: bool=False, offset: int=0, limit: int=15) -> dict:
    """Cross-probe schematic terminals to PCB pads by reference and pin. Identify renamed nets, missing or extra pads, split assignments and matching trace lengths. Use exact schematic names."""
    _,base = identify(identifier)
    report,_ = load(base)
    return comparison(base,report,net,differences_only,offset,limit)
