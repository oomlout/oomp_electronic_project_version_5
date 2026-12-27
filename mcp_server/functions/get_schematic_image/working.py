import base64

from mcp.types import CallToolResult, ImageContent, TextContent
from mcp_server.inspection.working import identify
from mcp_server.schematic.images.working import view


def working(identifier: str, sheet: int=1, reference: str="", span_mm: float=85,
            region_mm: list[float]|None=None, unit: str="") -> CallToolResult:
    """Return a native PNG rendered from the KiCad schematic PDF. Choose a 1-based sheet, optionally centre on a reference and numeric unit, or crop [left,top,width,height] mm. Use get_schematic_symbols for placements."""
    row,base = identify(identifier)
    image,meta = view(base,sheet,reference,region_mm,span_mm,unit)
    text = (f"{row['id']} | sheet {sheet} {meta['name']} | {meta['file']} | "
            f"region [left,top,width,height] mm {meta['region_mm']} | {meta['source_sha256']}")
    if meta["warnings"]:
        text += " | " + " ".join(meta["warnings"])
    return CallToolResult(content=[TextContent(type="text",text=text),
        ImageContent(type="image",mimeType="image/png",data=base64.b64encode(image).decode("ascii"))])
