"""Show the actual isolated vias on verified board-only prototyping sheets."""
from collections import Counter
from hashlib import sha256
from xml.etree import ElementTree

from kicad_agents import sexpr as sx
from boards.presentation.sheet.working import ACCENT,DIM,INK,PALE,draw_outline,frame,line,mm,text


def relative(points):
    left, top = min(x for x,y,d in points), min(y for x,y,d in points)
    return Counter((round(x-left,4),round(y-top,4),round(d,4)) for x,y,d in points)


def geometry(folder, cad, review):
    raw = (folder/"original/working.brd").read_bytes()
    pcb = (folder/cad["pcb"]).read_bytes()
    if sha256(raw).hexdigest()!=review["sha256"] or sha256(pcb).hexdigest()!=cad["pcb_sha256"]:
        raise ValueError("Via map needs the reviewed original and converted PCB")
    if review.get("empty_schematic"):
        sheet = ElementTree.parse(folder/"original/working.sch")
        if (sheet.find("./drawing/schematic") is None or sheet.findall(".//parts/part")
                or sheet.findall(".//nets/net") or sheet.findall(".//moduleinst")):
            raise ValueError("Expected an Eagle schematic without components or nets")
    original = [(float(v.get("x")),-float(v.get("y")),float(v.get("drill")))
                for v in ElementTree.fromstring(raw).findall("./drawing/board/signals/signal/via")]
    x0,y0 = cad["origin"]
    points = []
    for v in sx.children(sx.loads(pcb.decode("utf-8-sig")),"via"):
        x,y = map(float,sx.values(v,"at"))
        points.append((round(x-x0,4),round(y-y0,4),float(sx.value(v,"drill"))))
    if (not points or len(points)!=review["vias"] or not original or
            relative(points)!=relative(original)):
        raise ValueError("KiCad via positions or drills differ from the reviewed Eagle board")
    return sorted(points)


def guide(doc,info):
    cad = info["cad"]
    points = cad["prototyping"]
    p = frame(doc,info,"Prototyping field")
    draw_outline(p,cad,(40,100,505,460))
    text(p,40,88,"Front view",11,DIM)
    line(p,533,66,533,528,PALE)
    text(p,554,115,"Isolated contacts",15,INK,"hebo")
    text(p,554,149,"Each plated hole is on its own net.",11,DIM)
    text(p,554,168,"There are no assigned connector pins.",11,DIM)
    rows = [("Plated holes",str(len(points))),("Mechanical holes",str(len(cad["holes"])))]
    drills = {d for x,y,d in points}
    if len(drills)==1:
        rows.append(("Plated drill",mm(next(iter(drills)))+" mm"))
    for axis in (0,1):
        coords = sorted({p[axis] for p in points})
        steps = [round(b-a,4) for a,b in zip(coords,coords[1:])]
        if steps:
            rows.append(("Minimum "+"XY"[axis]+" spacing",mm(min(steps))+" mm"))
    for i,(label,value) in enumerate(rows):
        y=228+i*28
        text(p,554,y,label,10,DIM)
        text(p,804,y,value,11,ACCENT,"hebo",90,"right")
        line(p,554,y+8,804,y+8,PALE,.5)
    if info["project_eagle_via_array"].get("empty_schematic"):
        text(p,554,418,"The supplied schematic has no parts or nets.",10,INK)
        text(p,554,437,"Hole locations come from the PCB.",10,DIM)
    else:
        text(p,554,418,"The upstream design supplies a PCB only.",10,INK)
        text(p,554,437,"No schematic was supplied.",10,DIM)
    text(p,40,492,"Plated holes are shown in teal. Crosshairs mark mechanical holes.",10,DIM)
