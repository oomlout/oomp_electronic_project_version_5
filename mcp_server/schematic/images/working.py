"""Use the vector PDF for a complete sheet or a high-resolution detail view."""
import math

import pymupdf

from mcp_server.schematic.working import load
from mcp_server.schematic.query.working import sheet_at, component
from mcp_server.storage.working import LOCK

PT_MM = 72 / 25.4


def view(base, sheet=1, reference="", region_mm=None, span_mm=85.0, unit=""):
    if not math.isfinite(span_mm) or not 10 <= span_mm <= 500:
        raise ValueError("Use a span of 10 to 500 mm")
    if region_mm is not None and (reference or len(region_mm)!=4 or
            not all(math.isfinite(x) for x in region_mm) or min(region_mm[2:]) < 2):
        raise ValueError("Use a reference or [left,top,width,height] in mm with at least 2 mm per side")
    if unit and not reference:
        raise ValueError("Unit selection requires a reference")
    report, pdf = load(base,pdf=True)
    selection = sheet_at(report,sheet)
    with LOCK, pymupdf.open(stream=pdf,filetype="pdf") as doc:
        page = doc[sheet-1]
        clip = page.rect
        if reference:
            symbol = component(report,reference)
            candidates = [p for p in symbol["placements"] if p["page"]==sheet and len(p["at_mm"])==2
                          and (not unit or unit==p["unit"])]
            if not candidates:
                raise ValueError(f"No matching placement on this page. See get_schematic_symbols for {reference}.")
            x,y = candidates[0]["at_mm"]
            region_mm = [x-span_mm/2,y-span_mm*0.36,span_mm,span_mm*0.72]
        if region_mm is not None:
            x,y,w,h = region_mm
            clip = page.rect & pymupdf.Rect(x*PT_MM,y*PT_MM,(x+w)*PT_MM,(y+h)*PT_MM)
            if clip.is_empty or min(clip.width,clip.height) < PT_MM:
                raise ValueError("Requested area outside the sheet")
        scale = min(2048/clip.width,1600/clip.height,12)
        pixmap = page.get_pixmap(matrix=pymupdf.Matrix(scale,scale),clip=clip,alpha=False,annots=False)
        image = pixmap.tobytes("png")
        actual = [round(v/PT_MM,2) for v in (clip.x0,clip.y0,clip.width,clip.height)]
    return image, dict(sheet=sheet, name=selection["name"], file=selection["source"],
                       region_mm=actual, source_sha256=report["source_sha256"],warnings=report["warnings"])
