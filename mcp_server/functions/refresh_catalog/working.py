from mcp_server.catalog.working import refresh


def working() -> dict:
    """Reindex definitions and saved routing metrics after imports, CAD rebuilds or taxonomy edits."""
    return refresh()
