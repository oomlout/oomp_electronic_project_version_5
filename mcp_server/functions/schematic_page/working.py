from mcp_server.storage.working import board_dir
from mcp_server.schematic.images.working import view

URI = "oomp-project://schematic/{identifier}/{sheet}"
MIME = "image/png"


def working(identifier: str, sheet: int) -> bytes:
    """Read a schematic sheet as a PNG, using the exact project ID and 1-based page."""
    return view(board_dir(identifier),sheet)[0]
