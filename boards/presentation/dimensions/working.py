"""Overall PCB dimensions and a drill coordinate schedule in millimetres."""
from boards.presentation.sheet.working import ACCENT,DIM,INK,PALE,draw_outline,export,frame,line,mm,pdf,text


def draw(info,folder):
    doc=pdf.open()
    cad=info["cad"]
    w,h=cad["width"],cad["height"]
    holes=cad["holes"]
    total=max(1,(len(holes)+16)//17)
    for page in range(total):
        p=frame(doc,info,"Dimensioned outline",page+1,total)
        line(p,525,66,525,529)
        xy,s=draw_outline(p,cad,(100,129,488,449))
        x,y=xy(0,0)
        u,v=xy(w,h)
        for a in (x,u):
            line(p,a,y-4,a,y-25,DIM,.5)
            line(p,a-3,y-15,a+3,y-21)
        line(p,x,y-18,u,y-18)
        text(p,(x+u)/2,y-24,mm(w),11,INK,"cour",align="center")
        for b in (y,v):
            line(p,x-4,b,x-28,b,DIM,.5)
            line(p,x-16,b-3,x-22,b+3)
        line(p,x-19,y,x-19,v)
        text(p,x-24,(y+v)/2+3,mm(h),11,INK,"cour",46,"right")
        label = ("Approximate raster outline   /   reference only"
                 if cad.get("outline_method")=="dimension_raster" else "PCB outline   /   front view")
        text(p,32,485,label,11,INK,"hebo")
        text(p,32,503,"Origin at upper left of the outline bounds. X right, Y down.",9.3,DIM)
        text(p,505,485,f"{s*25.4/72:.3f} : 1",10,ACCENT,"cour",align="right")
        text(p,505,503,"at 100% print size",8.8,DIM,align="right")
        text(p,541,93,"Drill centres",14,INK,"hebo")
        text(p,808,93,f"{len(holes)} features",9,DIM,align="right")
        for a,label in zip((541,637,693,745),("Ref","X","Y","Drill")):
            text(p,a,118,label,9,ACCENT,"hebo")
        line(p,541,126,810,126,ACCENT)
        for i,hole in enumerate(holes[page*17:page*17+17]):
            b=142+18*i
            drill=mm(hole["drill_x"])
            if hole["drill_y"] != hole["drill_x"]:
                drill+=" x "+mm(hole["drill_y"])
            for a,field,limit in zip((541,637,693,745),(hole["reference"],mm(hole["x"]),mm(hole["y"]),drill),(90,50,48,64)):
                text(p,a,b,field,9,INK,"cour",limit)
            line(p,541,b+5,810,b+5,PALE,.4)
        if not holes:
            text(p,541,147,"No mechanical drills identified in the pad data.",10,DIM,width=263)
        text(p,541,464,"PCB thickness   "+mm(cad["thickness"])+" mm",10,INK,"hebo")
        text(p,541,483,"Includes locating and shield holes. Check the CAD",9,DIM)
        text(p,541,496,"for slots, rotations and cutouts before drilling.",9,DIM)
        text(p,541,513,"Board extents exclude component overhangs.",9,DIM)
    export(doc,folder/"dimensions_a4")
    doc.close()
