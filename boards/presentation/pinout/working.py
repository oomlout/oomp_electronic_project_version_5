"""Paginate connector contacts with the real PCB pad numbers and orientation."""
from boards.presentation.sheet.working import (
    ACCENT, DIM, INK, PALE, WHITE, draw_outline, export, frame, line, pdf, text,
)
from boards.presentation.pinout.layout.working import LEFT, route

FIELD = (123,123,338,439)
MUTED = (.39,.55,.57)


def viewport(cad, visible):
    """Preserve front orientation. Enlarge a small active region on dense sheets."""
    x0,y0,x1,y1 = FIELD
    width,height = x1-x0,y1-y0
    w,h = cad["width"],cad["height"]
    xs = [pin["x"] for pin in visible] or [w/2]
    ys = [pin["y"] for pin in visible] or [h/2]
    l,r,t,b = min(xs),max(xs),min(ys),max(ys)
    left,right,top,bottom = min(0,l),max(w,r),min(0,t),max(h,b)
    base = min(width/(right-left),height/(bottom-top))
    scale = min(base*3.5, (width-28)/max(.01,r-l), (height-35)/max(.01,b-t))
    detail = len(cad["pins"])>18 and len(visible)>=4 and scale>base*1.38
    if detail:
        cx,cy = (l+r)/2,(t+b)/2
    else:
        scale = base
        cx,cy = (right+left)/2,(bottom+top)/2
    def xy(x,y):
        return ((x0+x1)/2+(x-cx)*scale,(y0+y1)/2+(y-cy)*scale)
    window = (cx-width/(2*scale), cy-height/(2*scale),
              cx+width/(2*scale), cy+height/(2*scale))
    return xy,scale,window if detail else None


def board_view(page,cad,visible):
    xy,scale,window = viewport(cad,visible)
    x0,y0,x1,y1 = FIELD
    w,h = cad["width"], cad["height"]
    # Clip the magnified outline to the drawing field, never the label columns.
    with pdf.open() as scratch:
        crop = scratch.new_page(width=x1-x0+8,height=y1-y0+8)
        def local(x,y):
            a,b = xy(x,y)
            return a-x0+4,b-y0+4
        shape = crop.new_shape()
        for chain in cad["outline"]:
            shape.draw_polyline([local(*point) for point in chain])
        shape.finish(width=1.15,color=INK,closePath=False)
        shape.commit()
        for hole in cad["holes"]:
            x,y = local(hole["x"],hole["y"])
            rx,ry = [max(1,(hole[key] or .2)*scale/2) for key in ("drill_x","drill_y")]
            if x+rx<0 or x-rx>crop.rect.width or y+ry<0 or y-ry>crop.rect.height:
                continue
            crop.draw_oval((x-rx,y-ry,x+rx,y+ry),color=MUTED,fill=WHITE,width=.7)
        page.show_pdf_page(pdf.Rect(x0-4,y0-4,x1+4,y1+4),scratch,0)
    if window:
        locator,_ = draw_outline(page,dict(cad,holes=[]),(31,468,110,517))
        l,t,r,b = window
        a,c = locator(max(0,l),max(0,t))
        u,v = locator(min(w,r),min(h,b))
        if u>a and v>c:
            page.draw_rect((a,c,u,v),color=ACCENT,fill=ACCENT,fill_opacity=.22,width=1)
        text(page,126,488,"Detail shown in teal",10,ACCENT,"hebo")
        text(page,126,504,"Front view, both faces projected",9,DIM)
    else:
        text(page,32,488,"Front view",10,ACCENT,"hebo")
        text(page,32,504,"Both faces projected onto the outline",9,DIM)
    return xy


def callouts(page,cad,visible):
    xy = board_view(page,cad,visible)
    points = [xy(pin["x"],pin["y"]) for pin in visible]
    paths = route(points, (xy(0,0)[1],xy(0,cad['height'])[1]))
    if len(cad["pins"])<=150:
        for pin in cad["pins"]:
            x,y = xy(pin["x"],pin["y"])
            if 122<x<339 and 122<y<440 and (x,y) not in points:
                page.draw_circle((x,y),1.55,color=PALE,fill=WHITE,width=.55)
    for color,width in [(WHITE,2.45),(ACCENT,.85)]:
        for path in paths:
            u,v = path[-1]
            sign = -1 if u==LEFT else 1
            page.draw_polyline([*path,(u+sign*8,v)],color=color,width=width,closePath=False)
    for pin,path in zip(visible,paths):
        u,v = path[-1]
        sign = -1 if u==LEFT else 1
        align = "right" if sign<0 else "left"
        tx = u+sign*12
        addr = pin["reference"]+"."+pin["pin"]
        name = pin["name"] if pin["name"] not in ("","—") else "Unnamed"
        text(page,tx,v-.8,name,10,INK,"hebo",75,align)
        text(page,tx,v+8.7,addr,8,DIM,"cour",75,align)
    for point in points:
        page.draw_circle(point,2.65,color=WHITE,fill=ACCENT,width=.65)


def draw(info,folder):
    doc=pdf.open()
    cad=info["cad"]
    if cad.get("prototyping"):
        from boards.presentation.prototyping.working import guide
        guide(doc,info)
        export(doc,folder/"pinout",keywords="OOMP pinout 3")
        doc.close()
        return
    pins=cad["pins"]
    count=max(1,(len(pins)+17)//18)
    for page in range(count):
        visible=pins[page*18:page*18+18]
        p=frame(doc,info,"Connector guide",page+1,count)
        line(p,445,66,445,529,PALE)
        text(p,32,92,"Pad locations",11,ACCENT,"hebo")
        if visible:
            refs=list(dict.fromkeys(pin["reference"] for pin in visible))
            text(p,428,92,"   ".join(refs),9,DIM,"cour",285,"right")
        line(p,32,101,428,101,ACCENT)
        line(p,32,461,428,461,PALE)
        callouts(p,cad,visible)
        for x,label in zip((458,526,620),("Pad","Signal","Description")):
            text(p,x,92,label,10,ACCENT,"hebo")
        line(p,458,101,812,101,ACCENT)
        for i,pin in enumerate(visible):
            y=117+19.9*i
            address = pin["reference"]+"."+pin["pin"]
            # Keep the pad suffix visible even on long imported references.
            if len(address)>15:
                address = address[:5]+"..."+address[-7:]
            text(p,458,y,address,9,ACCENT,"cour",64)
            text(p,526,y,pin["name"],9.6,INK,"hebo",89)
            text(p,620,y,pin["description"],9.2,INK,"helv",192)
            line(p,458,y+6,812,y+6,PALE,.45)
        if not visible:
            text(p,458,132,"No connector pads identified. Check the PCB.",11,DIM)
        else:
            start=page*18+1
            text(p,458,488,f"Contacts {start}-{start+len(visible)-1} of {len(pins)}",10,ACCENT,"hebo")
            text(p,458,504,"See pinout.csv for full names, side and coordinates.",9,DIM)
    export(doc,folder/"pinout",keywords="OOMP pinout 3")
    doc.close()
