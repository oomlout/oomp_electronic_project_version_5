from mcp_server.inspection.working import identify
from mcp_server.schematic.working import cli, load, UNAVAILABLE
from mcp_server.schematic.query.working import overview


def working(identifier: str, net_query: str="", sheet: int=0, offset: int=0, limit: int=30) -> dict:
    """Open a KiCad schematic, listing sheets, image URIs, symbol counts and logical nets by pin count. Use a net substring or 1-based sheet index. No PCB inference for missing schematics."""
    row, base = identify(identifier)
    if cli.directory(base) is None:
        return dict(id=row["id"],available=False,note=UNAVAILABLE)
    report,_ = load(base)
    return overview(report,net_query,sheet,offset,limit)
