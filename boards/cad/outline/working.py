"""KiCad Edge.Cuts centre lines in board coordinates, including footprint cutouts."""
from math import atan2, cos, sin, dist, ceil, radians, tau
from kicad_agents.geometry import _circle_from_three_points, transform_point
from kicad_agents.sexpr import child, tag, value, values, children


def arc(origin, radius, start, sweep):
    count = max(2, ceil(abs(sweep)*12))
    fractions = [i/count for i in range(count+1)]
    # Include the extrema exactly so a sampled curve never shrinks the bounding box.
    for i in range(-8, 9):
        t = (tau*i/4-start)/sweep if sweep else -1
        if 0 < t < 1:
            fractions.append(t)
    return [(origin[0]+radius*cos(start+t*sweep), origin[1]+radius*sin(start+t*sweep))
            for t in sorted(fractions)]


def curve(points, depth=0):
    if depth == 5:
        return [points[0], points[-1]]
    rows = [points]
    while len(rows[-1]) > 1:
        row = rows[-1]
        rows.append([((a[0]+b[0])/2, (a[1]+b[1])/2) for a,b in zip(row,row[1:])])
    return curve([r[0] for r in rows],depth+1)[:-1] + curve([r[-1] for r in reversed(rows)],depth+1)


def shape(node, origin=(0,0), rotation=0):
    def point(record, key):
        return transform_point(tuple(map(float, values(record,key)[:2])), origin, rotation)

    kind = tag(node)[3:]
    if kind in ("poly", "curve"):
        pts = child(node,"pts")
        points = [transform_point(tuple(map(float, p[1:3])),origin,rotation) for p in children(pts,"xy")]
        return curve(points) if kind=="curve" else points+points[:1]
    if kind not in ("circle","arc","rect","line"):
        return []
    a = point(node, "center" if kind=="circle" else "start")
    b = point(node, "end")
    if kind == "rect":
        x,y = map(float,values(node,"start")[:2])
        u,v = map(float,values(node,"end")[:2])
        return [a, transform_point((u,y),origin,rotation), b, transform_point((x,v),origin,rotation), a]
    if kind == "circle":
        return arc(a,dist(a,b),0,tau)
    if kind == "arc":
        if not child(node,"mid"):
            return arc(a,dist(a,b),atan2(b[1]-a[1],b[0]-a[0]),radians(float(value(node,"angle",0))))
        m = point(node,"mid")
        circle = _circle_from_three_points(a,m,b)
        if circle:
            c,r = circle
            start,mid,end = (atan2(p[1]-c[1],p[0]-c[0]) for p in (a,m,b))
            sweep = (end-start)%tau
            if (mid-start)%tau > sweep:
                sweep -= tau
            return arc(c,r,start,sweep)
    return [a,b]


def edges(root, origin=(0,0), rotation=0):
    for node in root[1:]:
        if tag(node).startswith(("gr_","fp_")) and value(node,"layer")=="Edge.Cuts":
            points = shape(node,origin,rotation)
            if len(points)>1:
                yield points
