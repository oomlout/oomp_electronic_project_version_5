"""Generate local copper tasks without reporting assignment equality as routed continuity."""
from collections import Counter
import math
import random

from .protocol import compact, pad_result, point, row, track_read
from .schematic import context
from .views import copper


def observations(b,pins):
    return [pad_result(b,r,{p for ref,p in pins if ref==r}) for r in sorted({r for r,p in pins})]


def interior(group):
    """Require both ends of a removed segment to be identifiable on surviving copper."""
    nodes=Counter()
    for x in group:
        if x["kind"]=="segment":
            for p in ("start","end"):
                nodes[tuple(x[p])]+=1
        else:
            nodes[tuple(x["position"])]+=1
    for t in group:
        if t["kind"]=="segment" and t["width"]>0 and t["start"]!=t["end"]:
            if all(nodes[tuple(t[p])]==2 for p in ("start","end")):
                yield t


def short_path(group):
    """Accept a single nonbranching chain of segments between the exact two pad centres."""
    pads=[p for p in group if p["kind"]=="pad"]
    edges=[p for p in group if p["kind"]=="segment"]
    if len(pads)!=2 or len(edges)+2!=len(group) or not 1<=len(edges)<=2:
        return
    if len({(x["layers"][0],x["width"]) for x in edges})!=1:
        return
    path=[pads[0]["position"]]
    while edges:
        options=[e for e in edges if path[-1] in (e["start"],e["end"])]
        if len(options)!=1:
            return
        edge=options[0]
        edges.remove(edge)
        other=edge["end"] if edge["start"]==path[-1] else edge["start"]
        if other in path:
            return
        path.append(other)
    if path[-1]==pads[1]["position"]:
        return path


def bend_rule(path):
    """Describe a unique elbow without giving away the bend coordinate."""
    if len(path)==2:
        return "Use one straight segment."
    a,b,c=path
    u,v=([round(q[i]-p[i],6) for i in (0,1)] for p,q in ((a,b),(b,c)))
    if any(x*y<0 for x,y in zip(u,v)):
        return
    def kind(d):
        if d[0]==0:
            return "vertical"
        if d[1]==0:
            return "horizontal"
        if abs(d[0])==abs(d[1]):
            return "45-degree diagonal"
    first,last=kind(u),kind(v)
    if first and last and first!=last:
        return f"Use a {first} segment followed by a {last} segment without reversing direction."


def exercises(b,pdf,cap):
    rng=random.Random(b.meta["pcb_sha256"])
    names=sorted(b.features)
    rng.shuffle(names)
    counts=Counter()
    for name in names:
        group=b.features[name]
        if not name or len(group)>45 or any(g["kind"] not in ("pad","segment","via") for g in group):
            continue
        tracks=[x for x in group if x["kind"]=="segment"]
        if not tracks or len(tracks)>30:
            continue
        vias=[x for x in group if x["kind"]=="via"]
        if counts["measure"]<cap:
            counts["measure"]+=1
            length=sum(math.dist(x["start"],x["end"]) for x in tracks)
            yield row(b.meta,"pcb_understanding","measure_tracks",2,
                f"Inspect net {name} and sum the planar segment lengths to three decimal places. Count vias separately.",
                f"{length:.3f} mm of planar copper and {len(vias)} via(s).",
                reads=[track_read(name,group)],check=dict(length_mm=length,via_count=len(vias)))
        layers={x["layers"][0] for x in tracks}
        if len(layers)==1 and next(iter(layers)) in ("F.Cu","B.Cu") and counts["visual"]<cap//2+1:
            if max(math.dist(x["start"],x["end"]) for x in tracks)>1:
                counts["visual"]+=1
                yield row(b.meta,"pcb_understanding","identify_layer",1,
                          f"Which copper layer carries the highlighted traces on {name}?",
                          next(iter(layers)),images=[copper(b.features,name)])
        eligible=list(interior(group))
        if eligible and counts["track"]<cap:
            counts["track"]+=1
            t=rng.choice(eligible)
            ends=[t["start"],t["end"]]
            layer=t["layers"][0]
            adjacent=[x for x in tracks if x!=t and x["layers"]==t["layers"]
                      and any(p in ends for p in (x["start"],x["end"]))]
            width=("Match the adjacent trace width." if adjacent and all(x["width"]==t["width"] for x in adjacent)
                   else f"Use a width of {t['width']} mm.")
            yield row(b.meta,"pcb_reconstruction","track_gap",3,
                f"Inspect the surviving copper on {name}. Bridge the marked gap from {ends[0]} to {ends[1]} mm "
                f"on {layer} with one straight segment. {width}",
                ("kicad_create_track_segments",dict(net_name=name,layer=layer,width_mm=t["width"],
                    points=list(map(point,ends)),dry_run=True)),reads=[track_read(name,group,[t])],
                images=[copper(b.features,name,[t],ends)],check=dict(removed=[t]))
        if counts["via"]<max(1,cap//2):
            for v in vias:
                if set(v["layers"])!={"F.Cu","B.Cu"} or not 0<v["drill"]<v["size"]:
                    continue
                p=v["position"]
                if not {"F.Cu","B.Cu"}<={t["layers"][0] for t in tracks if p in (t["start"],t["end"])}:
                    continue
                if sum(x["position"]==p for x in vias)>1:
                    continue
                where=("where the front and back track endpoints coincide" if len(vias)==1 and
                       len({tuple(t[k]) for t in tracks if t["layers"][0]=="F.Cu" for k in ("start","end")}
                        & {tuple(t[k]) for t in tracks if t["layers"][0]=="B.Cu" for k in ("start","end")})==1
                       else f"at {p} mm")
                counts["via"]+=1
                yield row(b.meta,"pcb_reconstruction","via_gap",3,
                    f"Inspect {name} and preview the missing through via {where}. Use {v['size']} mm diameter "
                    f"and {v['drill']} mm drill.",("kicad_create_via",dict(net_name=name,**point(p),
                    diameter_mm=v["size"],drill_diameter_mm=v["drill"],dry_run=True)),
                    reads=[track_read(name,group,[v])],images=[copper(b.features,name,[v],[p])],check=dict(removed=[v]))
                break
    if b.meta["scope"]=="project":
        yield from combined(b,pdf,cap,rng)


def combined(b,pdf,cap,rng):
    nets=sorted(b.nets)
    rng.shuffle(nets)
    nets.sort(key=lambda n:b.matches[n]["status"] in ("same","renamed"))
    totals=Counter()
    for n in nets:
        pins=sorted(b.nets[n])
        match=b.matches[n]
        if not 2<=len(pins)<=8 or any(len(b.pads[r])>200 for r,p in pins):
            continue
        status=match["status"]
        reads=observations(b,pins)
        if any(not b.pads[r] for r,p in pins):
            continue
        good=status in ("same","renamed")
        if not good or totals["audit"]<cap//3+1:
            if totals["audit"]<cap:
                totals["audit"]+=1
                result={"multiple_pcb_nets":"The expected pads span multiple PCB nets.",
                        "missing_pads":"At least one expected pad is missing.",
                        "unassigned":"At least one pad has no net assignment.",
                        "extra_pads":"The PCB net includes additional pads.",
                        "renamed":"The terminal sets match under a different net name.",
                        "same":"Both the name and the terminal set match."}[status]
                physical={k:sorted(b.pcb[k]) for k in match["pcb_nets"]}
                if sum(map(len,physical.values()))<=30:
                    yield row(b.meta,"design_review","compare_"+status,3,
                        f"Compare schematic {n} {compact(pins)} with PCB terminal groups {compact(physical)}. "
                        "Check expected pads before diagnosing the assignment.",
                        result+" Check copper continuity separately.",reads=reads,check=match)
        if not good or len(match["pcb_nets"])!=1:
            continue
        name=match["pcb_nets"][0]
        group=b.features[name]
        if len(group)>45 or any(x["kind"] not in ("segment","pad","via") for x in group):
            continue
        if len([x for x in group if x["kind"]=="pad"])!=len(pins):
            continue
        if totals["cross"]<cap:
            totals["cross"]+=1
            images=[]
            if totals["cross"]%3==1:
                images=[context(b,pdf,pins[0][0]),copper(b.features,name)]
            yield row(b.meta,"schematic_to_pcb","resolve_net",2,
                f"The schematic has {n} on {compact(pins)}. Look up these pads, then request the board items on their shared net.",
                ("kicad_get_items_by_net",dict(net_name=name)),reads=reads,images=images,
                check=dict(assignment=status,pcb_net=name))
        if len(pins)!=2:
            continue
        if totals["fault"]<max(1,cap//3):
            totals["fault"]+=1
            r,p=rng.choice(pins)
            faulty=observations(b,pins)
            for _,args,res in faulty:
                if args["reference"]==r:
                    for pad in res["pads"]:
                        if pad["number"]==p:
                            pad["net"]=None
            yield row(b.meta,"design_review","masked_assignment",3,
                f"Check both pads of {n} {compact(pins)}. Which one has lost its PCB net assignment?",
                f"{r} pad {p} has no assigned PCB net. Confirm the intended net before editing.",reads=faulty,
                check=dict(injected="unassigned",reference=r,pin=p))
        eligible=list(interior(group))
        if not eligible or totals["bridge"]>=cap:
            continue
        totals["bridge"]+=1
        t=rng.choice(eligible)
        path=short_path(group)
        if path and bend_rule(path):
            removed=[x for x in group if x["kind"]=="segment"]
            start=next(p for p in group if p["kind"]=="pad" and p["position"]==path[0])
            instruction=(f"Route pad centre to pad centre, starting at {start['reference']} pad {start['number']}. "
                         +bend_rule(path))
        else:
            path=[t["start"],t["end"]]
            removed=[t]
            instruction=f"Join {path[0]} to {path[1]} mm using a single straight segment."
        layer=t["layers"][0]
        ends=[path[0],path[-1]]
        views=[context(b,pdf,pins[0][0]),copper(b.features,name,removed,ends)]
        prompt=(f"Complete the open PCB connection for schematic {n}, terminals {compact(pins)}. "
                f"Resolve the board net from the pads and inspect its copper. Use {layer} at {t['width']} mm width. {instruction}")
        yield row(b.meta,"schematic_to_pcb","route_bend" if len(path)>2 else "route_gap",5 if len(path)>2 else 4,prompt,
              ("kicad_create_track_segments",dict(net_name=name,points=list(map(point,path)),
                  layer=layer,width_mm=t["width"],dry_run=True)),
              reads=reads+[track_read(name,group,removed)],images=views,
              check=dict(removed=removed,schematic_net=n,terminals=pins,assignment=status))
