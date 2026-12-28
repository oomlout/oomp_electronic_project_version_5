import base64
from mcp.types import CallToolResult, ImageContent, TextContent
from mcp_server.inspection.working import identify
from mcp_server.images.working import image_with_metadata


def working(identifier: str, layer: str="F.Cu", net: str|None=None) -> CallToolResult:
    """Return a native MCP PNG. Use functional_blocks for the saved circuit diagram, F.Cu, B.Cu, In1.Cu, F.Silkscreen, F.Mask, Edge.Cuts or an image key from get_board. Copper layers optionally highlight one exact net's tracks, pads and vias. Layer plots use front projection, including the back."""
    row,base = identify(identifier)
    image, meta = image_with_metadata(base,layer,net)
    caption = f"{row['title']} | {row['id']} | {layer}"
    if meta.get("empty"):
        caption += " | Empty layer. KiCad exported no visible marks."
    if "viewbox_mm" in meta:
        caption += f" | Front projection, KiCad mm [x,y,w,h] {meta['viewbox_mm']}, pixel box [left,top,w,h] {meta['pixel_box']}"
    if net is not None:
        caption += f" | {net}: yellow traces, cyan pad and via centres, no zone highlighting"
    return CallToolResult(content=[TextContent(type="text",text=caption),
        ImageContent(type="image",mimeType="image/png",data=base64.b64encode(image).decode("ascii"))])
