"""Render training views from the sheet PDF or only the surviving geometry."""
from io import BytesIO
from functools import lru_cache
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import pymupdf


@lru_cache(maxsize=12)
def font(size, bold=False):
    root = Path(os.getenv("WINDIR","C:/Windows"))/"Fonts"
    for p in (root/("arialbd.ttf" if bold else "arial.ttf"),
              Path("/usr/share/fonts/truetype/dejavu")/("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")):
        if p.is_file():
            return ImageFont.truetype(str(p),size)
    return ImageFont.load_default(size=size)


def png(im):
    f=BytesIO()
    im.save(f,format="PNG",compress_level=3)
    return f.getvalue()


def crop(pdf, placement):
    page = pdf[placement["page"]-1]
    x,y = placement["at_mm"]
    mm = 72/25.4
    box = page.rect & pymupdf.Rect((x-32)*mm,(y-21)*mm,(x+32)*mm,(y+21)*mm)
    if box.width<30 or box.height<30:
        return None
    pix = page.get_pixmap(matrix=pymupdf.Matrix(4,4), clip=box, alpha=False, annots=False)
    return pix.tobytes("png")


def canvas(points, title, light=False):
    xs,ys=zip(*points)
    scale=min(500/max(max(xs)-min(xs),4),302/max(max(ys)-min(ys),4),55)
    def loc(p):
        return (round(320+(p[0]-(min(xs)+max(xs))/2)*scale),
                round(213+(p[1]-(min(ys)+max(ys))/2)*scale))
    im=Image.new("RGB",(640,436),"#f4f7fa" if light else "#0c2032")
    d=ImageDraw.Draw(im)
    for x in range(0,640,20):
        for y in range(50,388,20):
            d.point((x,y), fill="#a6b9c6" if light else "#466174")
    def finish(legend):
        d.rectangle((0,0,640,39),fill="#18384c")
        d.text((16,9),title,font=font(18,True),fill="white")
        d.rectangle((0,394,640,436),fill="#18384c")
        d.text((16,405),legend,font=font(16),fill="#d3edff")
        return png(im)
    return loc,scale,d,finish


def wire_image(wires, removed, ends):
    loc,scale,d,finish=canvas(ends,"SCHEMATIC    /    Wire detail",True)
    for wire in wires:
        if wire not in removed:
            d.line([loc(q) for q in wire],fill="#198567",width=3)
    for name,point in zip("AB",ends):
        x,y=loc(point)
        d.ellipse((x-6,y-6,x+6,y+6),fill="#e45523")
        d.text((x+6,y-23),name,font=font(17,True),fill="#213b47")
    return finish("Orange marks the requested endpoints. Only wire geometry is shown.")


def copper(features, net, removed=(), focus=()):
    items = features[net]
    def pts(t):
        if t["kind"]=="segment":
            return [t["start"],t["end"]]
        return [t["position"]] if t["kind"] in ("via","pad") else []
    points = [p for t in items if t not in removed for p in pts(t)]
    loc,scale,d,finish=canvas(focus or points, "PCB    /    Copper detail")
    for name,group in features.items():
        if name==net:
            continue
        for it in group:
            if it["kind"]=="segment":
                d.line(list(map(loc,pts(it))),fill="#233d52",width=max(1,round(it["width"]*scale)))
    for it in items:
        if it in removed or it["kind"]!="segment":
            continue
        layer=it["layers"][0]
        color={"F.Cu":"#ff785d","B.Cu":"#48c9ff"}.get(layer,"#b191ff")
        d.line(list(map(loc,pts(it))),fill=color,width=max(2,round(it["width"]*scale)))
    for it in items:
        if it in removed or it["kind"] not in ("pad","via"):
            continue
        x,y=loc(it["position"])
        via=it["kind"]=="via"
        radius=it["size"]/2 if via else min(it["size"])/2
        r=max(4,min(20,round(radius*scale)))
        d.ellipse((x-r,y-r,x+r,y+r),fill="#ffd178" if not via else "#68efcf")
        if via:
            d.ellipse((x-2,y-2,x+2,y+2),fill="#102235")
        elif len(items)<32:
            d.text((x,y-r-4),it["reference"]+"."+it["number"],font=font(13,True),
                   anchor="mb",fill="white",stroke_width=2,stroke_fill="#0c2032")
    for p in focus:
        x,y=loc(p)
        d.ellipse((x-12,y-12,x+12,y+12),outline="white",width=2)
    return finish("Coral  F.Cu      Blue  B.Cu      Violet  Inner      Gold  Pad      Mint  Via")
