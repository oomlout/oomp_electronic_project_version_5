"""Conservative paths over explicit track endpoints, drilled pads and vias."""
from collections import defaultdict
from heapq import heappop, heappush

from mcp_server.storage.working import page

NOTE = ("Shortest planar route in the saved endpoint graph. Same-net segments meet at coincident "
        "endpoints on the same layer. Vias and drilled pad centres join layers at zero cost. "
        "Ignores planes, pad area, mid-track intersections, vertical distances and electrical delay. "
        "An unresolved path is not evidence of an open circuit.")


def path(items, source, destination, offset=0, limit=50):
    graph = defaultdict(list)
    pads = defaultdict(list)

    def node(position,layer):
        return round(position[0],6),round(position[1],6),layer

    def edge(a,b,feature):
        cost = feature.get("length_mm",0)
        graph[a].append((b,cost,feature))
        graph[b].append((a,cost,feature))

    for item in items:
        kind = item["kind"]
        if kind in ("arc","segment"):
            layer = item["layers"][0]
            edge(node(item["start"],layer),node(item["end"],layer),item)
        elif kind in ("via","pad"):
            ends = [node(item["position"],layer) for layer in item["layers"]]
            if kind=="pad":
                pads[(item["reference"].casefold(),item["number"])].append(ends)
            if kind=="via" or item.get("drill"):
                for a,b in zip(ends,ends[1:]):
                    edge(a,b,item)

    def terminal(pin):
        choices = pads[(pin[0].casefold(),pin[1])]
        if len(choices)!=1 or not choices[0]:
            raise ValueError(f"Expected one copper pad for {pin} on this net. Check get_connections.")
        return choices[0]

    first = terminal(source)
    last = set(terminal(destination))
    best = {p:0 for p in first}
    previous = {}
    heap = []
    for p in first:
        heappush(heap,(0,p))
    while heap:
        distance,p = heappop(heap)
        if distance>best[p]:
            continue
        if p in last:
            steps = []
            while p in previous:
                a,item = previous[p]
                step = dict(kind=item["kind"],start_mm=a[:2],end_mm=p[:2],from_layer=a[2],to_layer=p[2],
                            length_mm=item.get("length_mm",0),uuid=item.get("uuid"))
                for field in ("width","drill","size","mid","reference","number"):
                    if field in item:
                        step[field] = item[field]
                steps.append((step,item))
                p = a
            compact = []
            prior = None
            for step,item in reversed(steps):
                if prior is item and item["kind"] in ("via","pad"):
                    compact[-1]["to_layer"] = step["to_layer"]
                else:
                    compact.append(step)
                prior = item
            return dict(status="found",length_mm=round(distance,6),via_count=sum(s["kind"]=="via" for s in compact),
                        method=NOTE,**page(compact,offset,limit))
        for q,cost,item in graph[p]:
            new = distance+cost
            if new < best.get(q,float("inf")):
                best[q] = new
                previous[q] = p,item
                heappush(heap,(new,q))
    return dict(status="unresolved",length_mm=None,method=NOTE,**page([],offset,limit))
