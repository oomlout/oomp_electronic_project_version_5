from mcp_server.schematic.query.working import lookup, symbols


def working(identifier: str, reference: str="", query: str="", sheet: int=0, pin: str="",
            offset: int=0, limit: int=30) -> dict:
    """Search schematic symbols, values, footprints or pin names. Give a reference to list pins, units, electrical types, nets, fields and sheet placements. Pin numbers are strings."""
    return symbols(lookup(identifier),reference,query,sheet,pin,offset,limit)
