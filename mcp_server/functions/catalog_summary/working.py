from mcp_server.catalog.working import summary
from boards.functional_blocks.mcp.working import summary as block_summary


def working() -> dict:
    """Discover board type names, complexity thresholds, coverage and indexing errors."""
    return dict(summary(),functional_blocks=block_summary())
