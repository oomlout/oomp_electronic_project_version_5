from mcp_server.inspection.working import inspect
from boards.functional_blocks.mcp.working import board_summary


def working(identifier: str) -> dict:
    """Inspect an exact board ID, six-character short ID or unique title. Includes evidence, complexity, measurements and image keys."""
    result = inspect(identifier)
    result["functional_blocks"] = board_summary(result["board"]["id"])
    return result
