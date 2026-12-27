from mcp_server.storage.working import HERE

URI = "oomp-project://docs/agent"
MIME = "text/markdown"


def working() -> str:
    """Read the board lookup and routing guide."""
    return (HERE/"AI.md").read_text(encoding="utf-8")
