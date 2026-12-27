from mcp_server.images.working import image_bytes
from mcp_server.storage.working import board_dir

URI = "oomp-project://image/{identifier}/{layer}"
MIME = "image/png"


def working(identifier: str, layer: str) -> bytes:
    """Return a PNG for the exact board ID and one layer or published image name."""
    return image_bytes(board_dir(identifier),layer)
