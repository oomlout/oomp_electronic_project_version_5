"""Extract the evidence used by all board publications from the converted KiCad PCB."""
from hashlib import sha256
import json
import re
from pathlib import Path

from kicad_agents import sexpr as sx
from kicad_agents.kicad_processing_agent import _footprint_record
from .outline.working import edges
from .connectors.working import connector, pin_rows


def parse(text):
    # Standard KiCad formatting separates top-level sections by indentation.
    # Skip tracks, zones and their often very large cached copper polygons.
    start = re.match(r'^\s*\(kicad_pcb[ \t]*\r?\n([ \t]+)\(', text)
    if start and text.rstrip().endswith("\n)"):
        blocks = re.split(r"(?m)^(?="+start[1]+r"\()", text)
        keep = ("(footprint ", "(module ", "(gr_", "(general", "(version ", "(net ")
        selected = [line for line in blocks[1:] if line.lstrip().startswith(keep)]
        if selected:
            try:
                result = sx.loads("(kicad_pcb\n"+"".join(selected).rstrip().removesuffix("\n)")+"\n)")
                if sx.board_footprints(result):
                    return result
            except sx.SExpressionError:
                pass
    return sx.loads(text)


def evidence(board):
    folder = board/"oomp_normalized"
    pcb = folder/"original_converted/working.kicad_pcb"
    if not pcb.exists():
        pcb = folder/"original/working.kicad_pcb"
    matches = folder/"oomp/matches.json"
    return pcb, matches


def _outside_board(hole, width, height):
    """Only rule out drills entirely beyond the outline bounds, even for rotated slots."""
    x, y = hole["x"], hole["y"]
    radius = max(hole["drill_x"], hole["drill_y"]) / 2
    return min(x, y, width-x, height-y) < -radius - 0.01


def resolved_reference(fp, matches, overrides):
    """Use the analysis key for an anonymous footprint when it has a record."""
    if fp["reference"] or not fp.get("uuid"):
        return fp["reference"]
    key = "board_only_" + fp["uuid"][:8]
    return key if key in matches or key in overrides else fp["reference"]


def extract(board, overrides=None, *, dimension_raster=None):
    overrides = overrides or {}
    pcb, matches = evidence(board)
    if not pcb.is_file():
        return dict(status="missing_cad", reason="No native or converted KiCad PCB available")
    raw = pcb.read_bytes()
    root = parse(raw.decode("utf-8-sig"))
    if sx.tag(root) != "kicad_pcb":
        raise ValueError(f"Invalid board {pcb}")
    metadata = dict(pcb=pcb.relative_to(board/"oomp_normalized").as_posix(),
                    pcb_sha256=sha256(raw).hexdigest(), units="mm",
                    coordinates="Front view, origin at upper left of Edge.Cuts bounds, X right and Y down")
    match_data = json.loads(matches.read_bytes()) if matches.exists() else {}
    current = match_data.get("pcb_sha256",metadata["pcb_sha256"]) == metadata["pcb_sha256"]
    metadata["match_source"] = ("current" if current else "stale") if match_data else "missing"
    refs = match_data.get("references",{}) if current else {}
    outline = list(edges(root))
    holes, pins, components = [], [], []
    for node in sx.board_footprints(root):
        fp = _footprint_record(node,pcb,pcb.parent)
        fp["reference"] = resolved_reference(fp,refs,overrides)
        pos = fp["position"]
        outline.extend(edges(node,(pos["x"],pos["y"]),pos["rotation"]))
        for hole in fp["mounting_holes"]:
            drill = hole["drill_size"]
            holes.append(dict(reference=fp["reference"],role=hole["role"],x=hole["position"]["x"],
                              y=hole["position"]["y"],drill_x=drill["x"],drill_y=drill["y"],
                              plating=hole["plating"]))
        ref = fp["reference"]
        match = refs.get(ref,{})
        if connector(fp,match,overrides):
            pins.extend(pin_rows(fp,overrides))
        if not fp["pads"] or fp["is_mounting_hole"] or match.get("status")=="not_applicable":
            continue
        components.append(dict(reference=ref,value=fp["value"],footprint=fp["library_id"],side=fp["side"],
                               status=match.get("status","unreviewed"),oomp_id=match.get("oomp_id") if match.get("accepted") else None,
                               candidate=match.get("proposed_oomp_id") if not match.get("accepted") else None))
    metadata.update(components=components)
    if not outline and dimension_raster:
        from .outline.raster.working import outline as raster_outline
        original = board/"oomp_normalized/original/working.brd"
        outline.append(raster_outline(original,raw.decode("utf-8-sig"),dimension_raster))
        metadata.update(outline_method="dimension_raster",
                        outline_warning="Approximate outer pixel boundary for reference only.")
    if not outline:
        return dict(metadata,status="missing_outline",reason="No supported Edge.Cuts graphics in PCB")
    xs,ys=zip(*(p for line in outline for p in line))
    x0,y0=min(xs),min(ys)
    w,h=round(max(xs)-x0,4),round(max(ys)-y0,4)
    if min(w,h)<=0:
        return dict(metadata,status="missing_outline",reason="Degenerate board outline")
    for point in holes+pins:
        point.update(x=round(point["x"]-x0,4),y=round(point["y"]-y0,4))
    # Overhanging modules can include locating holes outside the host PCB.
    outside = [hole for hole in holes if _outside_board(hole, w, h)]
    if outside:
        metadata["off_board_holes"] = outside
        holes = [hole for hole in holes if not _outside_board(hole, w, h)]
    general = sx.child(root,"general") or []
    thickness = sx.value(general,"thickness")
    return dict(metadata,status="ready",width=w,height=h,thickness=float(thickness) if thickness else None,
                origin=[round(x0,4),round(y0,4)],
                outline=[[[round(x-x0,4),round(y-y0,4)] for x,y in line] for line in outline],
                holes=holes, pins=pins)
