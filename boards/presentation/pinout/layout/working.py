"""Separate pad callouts on two vertical label columns, in page coordinates."""
from math import isfinite

LEFT, RIGHT = 113., 348.
TOP, BOTTOM = 121., 441.


def slots(ys, gap=27):
    """Closest ordered baselines with a minimum gap (pooled adjacent violators)."""
    if not ys:
        return []
    gap = min(gap, (BOTTOM-TOP)/max(1,len(ys)-1))
    ceiling = BOTTOM-gap*(len(ys)-1)
    pools = []
    for i,y in enumerate(sorted(ys)):
        pools.append((y-i*gap, 1))
        while len(pools)>1 and pools[-2][0] > pools[-1][0]:
            b,n = pools.pop()
            a,m = pools.pop()
            pools.append(((a*m+b*n)/(m+n),m+n))
    starts = [min(ceiling,max(TOP,a)) for a,m in pools for _ in range(m)]
    return [v+i*gap for i,v in enumerate(starts)]


def crosses(a,b,c,d):
    """Proper segment intersection. A common pad is allowed."""
    def turn(p,q,r):
        return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return turn(a,b,c)*turn(a,b,d)<0 and turn(c,d,a)*turn(c,d,b)<0


def _match(ys, available):
    """Assign an ordered subset of remaining slots by minimum vertical travel."""
    # A skipped slot cannot be between an assigned label and its pad. More
    # distant columns can therefore reach every unused slot horizontally.
    best = [(0,())] + [None]*len(ys)
    for v in available:
        for n in range(len(ys),0,-1):
            prev = best[n-1]
            if prev is None:
                continue
            option = prev[0]+abs(ys[n-1]-v), prev[1]+(v,)
            if best[n] is None or option < best[n]:
                best[n] = option
    return best[-1][1]


def _columns(order, coords):
    """Gather staggered pads into one bank if they can escape to distinct lanes."""
    columns = []
    for i in order:
        x,y = coords[i]
        if (not columns or x-coords[columns[-1][0]][0]>5 or
                any(abs(coords[j][1]-y)<4 and coords[j][0]!=x for j in columns[-1])):
            columns.append([])
        columns[-1].append(i)
    return columns


def _elbow(x,y,lane,v):
    """Clip right angles by at most 5 points, leaving long straight runs."""
    dy = abs(v-y)
    if dy < .001:
        return [(x,y), (0,y)]
    sign = 1 if v>y else -1
    a = min(5.,dy/2,x-lane)
    b = min(5.,dy-a,lane)
    pts = [(x,y)]
    for p in [(lane+a,y),(lane,y+sign*a),(lane,v-sign*b),(lane-b,v),(0,v)]:
        if abs(pts[-1][0]-p[0])+abs(pts[-1][1]-p[1])>1e-6:
            pts.append(p)
    return pts


def _side(points, indices, rail, gap, edges):
    direction = 1 if rail==LEFT else -1
    coords = {i:((points[i][0]-rail)*direction,points[i][1]) for i in indices}
    order = sorted(indices,key=lambda i:coords[i])
    columns = _columns(order,coords)
    available = slots([coords[i][1] for i in indices],gap)
    paths = {}
    edge = 0
    cost = 0.
    for column in columns:
        column.sort(key=lambda i:coords[i][1])
        ys = [coords[i][1] for i in column]
        chosen = _match(ys,available)
        available = [v for v in available if v not in chosen]
        near = min(coords[i][0] for i in column)
        # When two vertical intervals overlap, route the inner turn first.
        # Upward and downward paths can reuse lanes on opposite ends.
        levels = [0]*len(ys)
        for forward in (True,False):
            seq = range(len(ys)) if forward else reversed(range(len(ys)))
            for j in seq:
                if (chosen[j]>ys[j])!=forward:
                    continue
                earlier = range(j) if forward else range(j+1,len(ys))
                levels[j] = max((levels[k]+1 for k in earlier if
                               (chosen[k]>=ys[j]-3 if forward else chosen[k]<=ys[j]+3)), default=0)
        count = max(levels)+1
        pitch = min(5.5,(near-edge)/(count+1))
        for i,v,depth in zip(column,chosen,levels):
            x,y = coords[i]
            lane = near-pitch*(count-depth)
            path = _elbow(x,y,lane,v)
            paths[i] = [(rail+direction*u,t) for u,t in path]
            cost += x + abs(y-v) + 3*(len(path)-2)
            edge_y = min((abs(v-y0) for y0 in edges), default=10)
            cost += max(0,5-edge_y)*12
            if count>1:
                cost += max(0,4.5-pitch)*5
        edge = max(coords[i][0] for i in column)
    return cost,paths


def route(points, edges=()):
    """Return a trace from each original pad to its label rail in CSV order."""
    if not points:
        return []
    if len(points)>18:
        raise ValueError("Paginate before routing (18 contacts per page)")
    if any(not LEFT<x<RIGHT or not isfinite(y) for x,y in points):
        raise ValueError("Project pads between the label columns before routing")
    order = sorted(range(len(points)),key=lambda i:points[i])
    n = len(points)
    ideal = sum(x<(LEFT+RIGHT)/2 for x,y in points)
    splits = {ideal,n//2,(n+1)//2,(2*ideal+n)//4}
    best = None
    for split in sorted(splits):
        if max(split,n-split)>13:
            continue
        paths = {}
        cost = 3*(split-n/2)**2
        for rail,group in [(LEFT,order[:split]), (RIGHT,order[split:])]:
            price,side = min((_side(points,group,rail,gap,edges) for gap in (25,29,33)),key=lambda s:s[0])
            paths.update(side)
            cost += price
        if best is None or cost<best[0]:
            best = cost, [paths[i] for i in range(n)]
    return best[1]
