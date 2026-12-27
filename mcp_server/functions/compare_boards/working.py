from mcp_server.inspection.working import inspect


def working(identifiers: list[str]) -> dict:
    """Compare two to six reference designs by dimensions, routed layers, widths, vias and component count."""
    if not 2 <= len(identifiers) <= 6:
        raise ValueError("Compare 2 to 6 boards")
    boards = [inspect(identifier) for identifier in identifiers]
    return dict(boards=[dict(**b["board"], routing=b["routing"],warnings=b["warnings"]) for b in boards],
                method=boards[0]["method"])
