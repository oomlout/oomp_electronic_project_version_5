from mcp_server.catalog.working import search
from mcp_server.inspection.working import view
from mcp_server.storage.working import page


def working(query: str="", board_type: str="", complexity: str="", owner: str="", component: str="",
            net: str="", min_layers: int|None=None, max_layers: int|None=None,
            min_components: int|None=None, max_components: int|None=None,
            min_vias: int|None=None, max_vias: int|None=None, min_trace_mm: float|None=None,
            max_trace_mm: float|None=None, current_only: bool=False, sort: str="relevance",
            offset: int=0, limit: int=10, generate_layers: list[str]|None=None,
            has_schematic: bool|None=None, schematic_symbol: str="", schematic_net: str="",
            schematic_pin: str="", min_sheets: int|None=None, min_symbols: int|None=None,
            max_symbols: int|None=None, generate_schematic: bool=False) -> dict:
    """Find designs by title, board_type, complexity, component, PCB net or numeric ranges. Filter indexed schematics by symbol/value, logical net or pin name substrings (board-level), sheet or symbol counts. Sort by title, components, score, layer_count, vias, tracks, trace_length_mm, sheets, schematic_symbols or schematic_nets with optional '-' prefix. Prepare sheets or selected PCB layers for at most three results."""
    rows = search(query,board_type,complexity,owner,component,net,min_layers,max_layers,min_components,
                  max_components,min_vias,max_vias,min_trace_mm,max_trace_mm,sort,current_only,
                  has_schematic,schematic_symbol,schematic_net,schematic_pin,min_sheets,min_symbols,max_symbols)
    result = page(rows,offset,limit,50)
    if generate_layers or generate_schematic:
        if len(result["items"]) > 3:
            raise ValueError("Set limit to 3 or less when generating images")
        for row in result["items"]:
            if generate_layers:
                row["images"] = view(row,generate_layers)
            if generate_schematic:
                from mcp_server.functions.get_schematic.working import working as inspect_sheet
                info = inspect_sheet(row["id"],limit=1)
                row["schematic"] = {k:v for k,v in info.items() if k in ("available","sheets","counts","warnings","note")}
    return result
