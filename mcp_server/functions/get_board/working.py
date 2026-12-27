from mcp_server.inspection.working import inspect


def working(identifier: str) -> dict:
    """Inspect an exact board ID, six-character short ID or unique title. Includes evidence, complexity, measurements and image keys."""
    return inspect(identifier)
