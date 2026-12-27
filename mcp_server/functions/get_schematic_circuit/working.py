from mcp_server.schematic.query.working import circuit, lookup


def working(identifier: str, reference: str, pin: str="", offset: int=0, limit: int=10) -> dict:
    """Explore a reference pin by pin. Show neighbours on each net and the opposite nets of two-terminal parts, useful for studying pull-ups, series parts, dividers or bypass capacitors."""
    return circuit(lookup(identifier),reference,pin,offset,limit)
