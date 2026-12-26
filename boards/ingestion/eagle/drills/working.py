"""Compare mechanical Eagle holes with the published drill schedule. Read only."""
import argparse
from collections import Counter
import json
from math import isfinite
import re
import xml.etree.ElementTree as ET

import yaml

from boards.ingestion.eagle.feather.working import named, placed_xy


def source_holes(board):
    """Standalone and footprint holes only. Plated pads and vias are separate."""
    for hole in board.findall(".//board/plain/hole"):
        yield "plain", float(hole.attrib["x"]), float(hole.attrib["y"]), float(hole.attrib["drill"])
    for element in board.findall(".//board/elements/element"):
        library = named(board, ".//board/libraries/library", element.attrib["library"])
        package = named(library, "packages/package", element.attrib["package"])
        for hole in package.findall("hole"):
            x,y = placed_xy(element, hole)
            yield element.attrib["name"], x, y, float(hole.attrib["drill"])


def compare(board, cad, left, top):
    """The independent datum is the top left of the Eagle outline bounds, in mm."""
    original = list(source_holes(board))
    if not original:
        raise ValueError("No Eagle hole elements to check")
    if not all(isfinite(v) for v in (left,top)):
        raise ValueError("Expected finite outline coordinates")
    available = Counter((p["x"],p["y"],p["drill_x"],p["drill_y"])
                        for section in ("holes","off_board_holes")
                        for p in cad.get(section,[]) if p["plating"]=="unplated")
    missing = []
    for ref,x,y,diameter in original:
        target = x-left, top-y, diameter, diameter
        choices = [row for row in available if all(
            abs(value-expected) <= tolerance
            for value,expected,tolerance in zip(row,target,(.002,.002,.0001,.0001)))]
        if len(choices)>1:
            raise ValueError(f"Ambiguous drill match at {ref} ({x},{y})")
        if not choices:
            missing.append(dict(reference=ref,x=x,y=y,drill=diameter))
        else:
            found = choices[0]
            available[found] -= 1
            if not available[found]:
                del available[found]
    return dict(source_holes=len(original), standalone=sum(r=="plain" for r, *_ in original),
                matched=len(original)-len(missing), missing=missing, extra=list(available.elements()),
                outside=sum(p["plating"]=="unplated" for p in cad.get("off_board_holes",[])))


def inspect(key, left, top):
    from boards.ingestion.publish.working import candidates, verified_input, ROOT
    from boards.definitions.sources.working import checksum
    if not re.fullmatch(r"oomp_project_github_[a-z0-9_]+",key):
        raise ValueError("Use the complete board ID")
    revision = dict(candidates()).get(key)
    if not revision:
        raise ValueError("Missing source receipt")
    path, record = verified_input(key,revision)
    if record["source"]["format"] != "eagle":
        raise ValueError("Expected an Eagle board")
    board = ET.parse(path.parent/"original/working.brd")
    data = yaml.load(path.read_bytes(),Loader=getattr(yaml,"CSafeLoader",yaml.SafeLoader))
    cad = data.get("cad",{})
    pcb = ROOT/"parts"/key/"oomp_normalized/original_converted/working.kicad_pcb"
    if cad.get("status") != "ready" or cad.get("pcb_sha256") != checksum(pcb):
        raise ValueError("Expected current converted PCB data in working.yaml")
    return dict(id=key,commit=revision,**compare(board,cad,left,top))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id")
    parser.add_argument("--origin", type=float, nargs=2, required=True, metavar=("LEFT","TOP"),
                        help="Upper-left bounds of the source Eagle outline in millimetres")
    args = parser.parse_args()
    report = inspect(args.id,*args.origin)
    print(json.dumps(report,indent=2))
    return int(bool(report["missing"] or report["extra"]))


if __name__ == "__main__":
    raise SystemExit(main())
