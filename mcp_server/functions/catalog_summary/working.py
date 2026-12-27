from mcp_server.catalog.working import summary


def working() -> dict:
    """Discover board type names, complexity thresholds, coverage and indexing errors."""
    return summary()
