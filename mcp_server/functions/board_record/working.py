from mcp_server.inspection.working import inspect
import json

URI = "oomp-project://board/{identifier}"
MIME = "application/json"


def working(identifier: str) -> str:
    """Get board design evidence and available layers."""
    return json.dumps(inspect(identifier),ensure_ascii=False)
