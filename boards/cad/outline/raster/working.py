"""Reconstruct a reviewed Eagle Dimension bitmap for reference sheets only."""
from collections import defaultdict
from decimal import Decimal
import re
from xml.etree import ElementTree


def units(value):
    """Use integer 0.1 micrometre coordinates to compare imported tiles exactly."""
    scaled = Decimal(str(value)) * 10000
    if not scaled.is_finite() or scaled != int(scaled):
        raise ValueError("Unexpected precision in Dimension bitmap")
    return int(scaled)


def perimeter(cells, pitch):
    """Trace just the outside of one enclosing stroke. Retain exact pixel steps."""
    if pitch <= 0 or not cells:
        raise ValueError("Invalid Dimension bitmap")
    edges = set()
    for x,y in cells:
        corners = [(x,y),(x+pitch,y),(x+pitch,y+pitch),(x,y+pitch),(x,y)]
        for a,b in zip(corners,corners[1:]):
            if (b,a) in edges:
                edges.remove((b,a))
            else:
                edges.add((a,b))
    outgoing = defaultdict(list)
    for a,b in edges:
        outgoing[a].append(b)
    start = min(outgoing)
    a = start
    seen, points = set(), []
    while True:
        if a in seen or len(outgoing[a]) != 1:
            raise ValueError("Ambiguous outer edge in Dimension bitmap")
        seen.add(a)
        b, = outgoing[a]
        if len(points)>1 and any(points[-2][i]==points[-1][i]==a[i] for i in (0,1)):
            points.pop()
        points.append(a)
        if b == start:
            break
        a = b
    points.append(start)
    area2 = sum(x*v-y*u for (x,y),(u,v) in zip(points,points[1:]))
    if area2 <= 2*len(cells)*pitch**2:
        raise ValueError("Dimension bitmap does not enclose a board")
    # Interior pixels can touch diagonally. The outer path above cannot branch.
    todo = [min(cells)]
    remaining = set(cells)
    while todo:
        x,y = todo.pop()
        if (x,y) in remaining:
            remaining.remove((x,y))
            todo.extend((x+i,y+j) for i in (-pitch,0,pitch) for j in (-pitch,0,pitch)
                        if (x+i,y+j) in remaining)
    if remaining:
        raise ValueError("Disconnected Dimension bitmap")
    return [(x/10000,y/10000) for x,y in points]


def outline(original, converted, review):
    """Accept only the reviewed square grid and a matching set of KiCad zones."""
    pitch = units(review["pitch_mm"])
    expected = review["tiles"]
    tree = ElementTree.parse(original)
    source = set()
    for item in tree.findall(".//board/plain/*[@layer='20']"):
        if item.tag != "rectangle" or item.get("rot"):
            raise ValueError("Mixed or rotated Dimension geometry")
        x,y,u,v = (units(item.attrib[k]) for k in ("x1","y1","x2","y2"))
        if u-x != pitch or v-y != pitch or (x,-v) in source:
            raise ValueError("Invalid source tile")
        source.add((x,-v))
    cells = set()
    for zone in re.split(r'(?m)^[ \t]+\(zone\s+\(layer "Edge.Cuts"\)',converted)[1:]:
        polygon = re.split(r"(?m)^[ \t]+\)[ \t]*\r?$",zone.split("(polygon",1)[-1],maxsplit=1)[0]
        pts = [(units(x),units(y)) for x,y in re.findall(r"\(xy ([-.\d]+) ([-.\d]+)\)",polygon)]
        if len(pts) != 4:
            raise ValueError("Expected four corners per imported tile")
        x,y = min(pts)
        if (set(pts) != {(x,y),(x+pitch,y),(x,y+pitch),(x+pitch,y+pitch)}
                or (x,y) in cells):
            raise ValueError("Invalid imported tile")
        cells.add((x,y))
    if not source or len(source)!=expected or len(cells)!=expected:
        raise ValueError("Unexpected number of Dimension tiles")
    sx,sy = min(source)
    cx,cy = min(cells)
    if {(x-sx+cx,y-sy+cy) for x,y in source} != cells:
        raise ValueError("Converted tiles differ from Eagle")
    return perimeter(cells,pitch)
