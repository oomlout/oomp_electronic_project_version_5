from mcp_server.catalog.working import resolve
from mcp_server.inspection.working import view


def working(identifier: str, layers: list[str]|None=None, schematic: bool=False) -> dict:
    """Prepare local routing and PNGs (all by default). Set schematic=true to add the KiCad netlist and sheets. Use layers=[] for schematic only."""
    row = resolve(identifier)
    result = dict(id=row["id"])
    if layers!=[] or not schematic:
        result["images"] = view(row,layers or ["all"])
    if schematic:
        from mcp_server.functions.get_schematic.working import working as inspect_sheet
        result["schematic"] = inspect_sheet(row["id"],limit=1)
    return result
