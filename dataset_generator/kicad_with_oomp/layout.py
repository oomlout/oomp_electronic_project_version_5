"""Constrained local geometry on translated practice boards. Never dispatch an edit."""
from math import dist,hypot
import random
from dataset_generator.protocol import point,compact
from dataset_generator.views import canvas,font
from .dialogue import KI,conversation,step,preference,key


def xy(x,y):
    return [round(x,5),round(y,5)]


def plus(a,b):
    return xy(a[0]+b[0],a[1]+b[1])


def gap(p,a,b):
    """Distance to a closed segment, including both endpoints."""
    dx,dy=b[0]-a[0],b[1]-a[1]
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)))
    return hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)


def score(path,rule):
    """Return feasible before infeasible, then shorter planar length."""
    if rule["kind"]=="move":
        x,y=path
        radius=rule["radius"]
        left,top,right,bottom=rule["bounds"]
        legal=left+radius<=x<=right-radius and top+radius<=y<=bottom-radius
        legal=legal and dist(path,rule["obstacle"])>radius+rule["block"]
        length=dist(plus(path,rule["offset"]),rule["target"])
    else:
        legs=list(zip(path,path[1:]))
        legal=all(gap(rule["obstacle"],a,b)>rule["block"]+rule["clearance"]+rule["width"]/2 for a,b in legs)
        length=sum(dist(a,b) for a,b in legs)
    return (not legal,round(length,6))


def diagram(rule,choices):
    move=rule["kind"]=="move"
    if move:
        x,y,u,v=rule["bounds"]
        points=[(x,y),(u,v)]
    else:
        points=[p for path in choices for p in path]
    loc,scale,d,finish=canvas(points,"PLACEMENT    /    Candidate centres" if move else "ROUTING    /    Candidate paths")
    def disk(p,r,fill,border=None):
        a,b=loc(p)
        d.ellipse((a-r,b-r,a+r,b+r),fill=fill,outline=border,width=2)
    if move:
        d.rectangle([loc((x,y)),loc((u,v))],outline="#a1b9d5",width=2)
    for name,p,color in zip("AB",choices,("#82e4d2","#92b6ff")):
        if move:
            disk(p,scale*rule["radius"],None,color)
            disk(plus(p,rule["offset"]),4,color)
            a,b=loc(p)
        else:
            d.line([loc(v) for v in p],fill=color,width=3)
            a,b=loc(p[1])
        d.text((a+5,b-23),name,font=font(17,True),fill=color,stroke_width=2,stroke_fill="#0c2032")
    disk(rule["obstacle"],rule["block"]*scale,"#dc5861")
    for p in ([rule["target"]] if move else [choices[0][0],choices[0][-1]]):
        disk(p,6,"#ffce62")
    return finish("Red: exclusion   /   Gold: target pad   /   Y increases down" if move else
                  "Red: obstacle   /   Gold: endpoints   /   Y increases down")


def pads(ref,items):
    return step(KI,"kicad_get_pads",dict(reference=ref),dict(ok=True,pads=[
        dict(number=num,position=point(pos),net=dict(name=net),footprint=dict(reference=ref))
        for num,pos,net in items]))


def placement(meta,seed,i,research=()):
    rng=random.Random(key([meta["board_id"],"place",seed["ref"],i]))
    ref=seed["ref"]
    cx,cy=rng.randint(30,130),rng.randint(30,90)
    offset=seed["offset"]
    radius=seed["radius"]
    unit=round(max(radius+1,2),3)
    direction=rng.choice([-1,1])
    target=[cx,cy]
    one=xy(cx+direction*unit*2,cy+unit*rng.choice([1,-1]))
    two=xy(cx-direction*unit*4,cy+unit*rng.choice([1,-1]))
    previous=xy(cx,cy+unit*4)
    mode=i%3
    obstacle=plus(one,[0.3,0.1]) if mode==1 else xy(cx+unit,cy-unit*3)
    if mode==2:
        two=xy(cx-direction*(unit*6-radius/2),cy)
    bounds=xy(cx-unit*6,cy-unit*5)+xy(cx+unit*6,cy+unit*5)
    rule=dict(kind="move",target=target,offset=offset,radius=radius,block=.55,obstacle=obstacle,bounds=bounds)
    choices=[one,two]
    rng.shuffle(choices)
    ranks=[score(p,rule) for p in choices]
    if ranks[0]==ranks[1] or all(x[0] for x in ranks):
        raise ValueError("Ambiguous placement")
    best=ranks.index(min(ranks))
    def move(p):
        return dict(reference=ref,**point(p),dry_run=True)
    num=seed["number"]
    net="LOCAL_"+str(i+1)
    reads=list(research)+[pads(ref,[(num,plus(previous,offset),net)]),pads("J_TARGET",[("1",target,net)])]
    prompt=(f"Practice layout. Move {ref} from origin {previous}. Keep its orientation. "
        f"Read its pad {num} and J_TARGET.1. Compare centre A {choices[0]} and B {choices[1]}. "
        f"Keep the {radius} mm radius footprint envelope inside [left,top,right,bottom] {bounds}. "
        f"Avoid the 0.55 mm radius exclusion at {obstacle}. Minimize the distance from pad {num} to J_TARGET.1. Preview the move.")
    if research:
        prompt=f"Check the recorded {ref} footprint on reference {meta['board_id']} first. "+prompt
    target_args=move(choices[best])
    r=conversation(meta,"placement","place_clearance" if mode else "place_distance",prompt,reads,
        (KI+"__kicad_move_footprint",target_args),image=diagram(rule,choices) if i%4==0 else None,
        proof=dict(rule=rule,choices=choices,selected=best,scores=ranks,geometry="synthetic local board, offset from reference pad pair"))
    return r,preference(r,move(choices[1-best]),"footprint exclusion or boundary" if ranks[1-best][0] else "longer pad-to-pad distance")


def routing(meta,seed,i,research=()):
    rng=random.Random(key([meta["board_id"],"route",seed["net"],i]))
    layer,width=seed["layer"],seed["width"]
    a=[rng.randint(24,128),rng.randint(25,110)]
    x=rng.choice([-1,1])*rng.randint(9,21)
    y=rng.choice([-1,1])*rng.randint(5,8)
    b=plus(a,[x,y])
    delta=abs(y)*(1 if x>0 else -1)
    horizontal=plus(a,[x-delta,0])
    diagonal=plus(a,[delta,y])
    mode=i%3
    choices=[[a,horizontal,b],[a,diagonal,b]]
    if mode==2:
        choices[1]=[a,plus(a,[x,0]),b]
        obstacle=plus(a,[0,y])
    else:
        blocked=choices[mode]
        obstacle=xy((blocked[0][0]+blocked[1][0])/2,(blocked[0][1]+blocked[1][1])/2)
        if min(gap(obstacle,start,end) for start,end in zip(choices[1-mode],choices[1-mode][1:]))<=1.8:
            obstacle=blocked[1]
    rng.shuffle(choices)
    rule=dict(kind="route",width=width,clearance=.2,obstacle=obstacle,block=.6)
    ranks=[score(p,rule) for p in choices]
    if ranks[0]==ranks[1] or all(d[0] for d in ranks):
        return None
    best=ranks.index(min(ranks))
    net="SIG_"+str(i+1)
    def draw(path):
        return dict(points=[point(p) for p in path],net_name=net,width_mm=width,layer=layer,dry_run=True)
    reads=list(research)+[pads("TP1",[("1",a,net)]),pads("TP2",[("1",b,net)])]
    prompt=(f"In the isolated routing exercise read TP1.1 and TP2.1 on {net}. Preview a {width} mm {layer} trace "
        f"from TP1.1 to TP2.1 via A {choices[0][1]} or B {choices[1][1]}. Avoid a disk at {obstacle} "
        "of radius 0.6 mm with 0.2 mm clearance from the copper edge. Choose the shorter valid path.")
    if research:
        prompt=f"First inspect reference {meta['board_id']} net {seed['net']} for its saved geometry. "+prompt
    r=conversation(meta,"routing","route_shorter" if mode==2 else "route_clearance",prompt,reads,
        (KI+"__kicad_create_track_segments",draw(choices[best])),image=diagram(rule,choices) if i%4==0 else None,
        proof=dict(rule=rule,choices=choices,selected=best,scores=ranks,reference_net=seed["net"],
                   geometry="synthetic local board with observed width and layer"))
    return r,preference(r,draw(choices[1-best]),"obstacle clearance" if ranks[1-best][0] else "longer planar path")
