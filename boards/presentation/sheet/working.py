"""Shared A4 drawing frame, typography, projection and exports."""
import hashlib
import math
from pathlib import Path
import pymupdf as pdf
from project_config import PROJECT_URL

INK=(.09,.15,.17)
DIM=(.29,.36,.39)
ACCENT=(.0,.39,.43)
PALE=(.80,.85,.85)
LIGHT=(.93,.96,.96)
WHITE=(1,1,1)
BOX=pdf.Rect(0,0,842,595)


def mm(value):
    return f"{value:.3f}".rstrip("0").rstrip(".") if value is not None else "?"


def line(p,x,y,u,v,color=INK,width=.7):
    p.draw_line((x,y),(u,v),color=color,width=width)


def text(p,x,y,label,size=10,color=INK,font="helv",width=None,align="left"):
    value = " ".join(str(label).split()).replace("—","-").replace("×","x").encode("latin-1","replace").decode("latin-1")
    length = pdf.get_text_length(value,fontname=font,fontsize=size)
    if width and length>width:
        adjusted=max(size*.78, size*width/length)
        limit=int(len(value)*width*size/(length*adjusted))
        if limit<len(value):
            value = value[:max(1,limit-3)]+"..."
        size=adjusted
        length=pdf.get_text_length(value,fontname=font,fontsize=size)
        while length>width and len(value)>4:
            value=value[:-4]+"..."
            length=pdf.get_text_length(value,fontname=font,fontsize=size)
    origin=x-{"left":0,"center":length/2,"right":length}[align]
    p.insert_text((origin,y),value,fontsize=size,fontname=font,color=color)


def frame(doc,info,title,page=1,total=1):
    p=doc.new_page(width=842,height=595)
    cad=info["cad"]
    p.draw_rect((17,17,825,578),color=INK,width=1.4)
    line(p,17,66,825,66)
    text(p,32,47,info["title"],19,INK,"hebo",525)
    text(p,810,46,title.upper(),11,ACCENT,"hebo",229,"right")
    line(p,17,529,825,529)
    for x in [320,562,716]:
        line(p,x,529,x,578)
    label = hashlib.md5(info["id"].encode(),usedforsecurity=False).hexdigest()[:6]
    text(p,31,548,info["project_github_repository"],10,INK,"hebo",275)
    text(p,31,565,info["project_git_ref"]+"  /  "+info["project_version"],9,DIM,"cour",275)
    text(p,333,548,"oom.lt/"+label,11,ACCENT,"hebo")
    text(p,333,565,info.get("words",""),9,INK,"cour",220)
    p.insert_link({"kind":pdf.LINK_URI,"from":pdf.Rect(324,532,558,576),
                   "uri":f"{PROJECT_URL}/tree/main/parts/{info['id']}"})
    text(p,575,548,"MD5-6    "+label.upper(),9,INK,"cour")
    text(p,575,565,"PCB    /    mm",9,DIM,"cour")
    text(p,729,548,f"A4    {page} / {total}",10,INK,"hebo",80)
    text(p,729,565,"CAD reference",8.7,DIM)
    return p


def projection(cad, box):
    x,y,u,v = box
    scale=min((u-x)/cad["width"], (v-y)/cad["height"])
    a=(x+u-scale*cad["width"])/2
    b=(y+v-scale*cad["height"])/2
    return (lambda px,py:(a+scale*px,b+scale*py)),scale


def draw_outline(p,cad,box):
    xy,scale=projection(cad,box)
    path=p.new_shape()
    for chain in cad["outline"]:
        path.draw_polyline([xy(*point) for point in chain])
    path.finish(width=1.05,color=INK,closePath=False)
    path.commit()
    if cad.get("prototyping"):
        field=p.new_shape()
        for x,y,drill in cad["prototyping"]:
            field.draw_circle(xy(x,y),drill*scale/2)
        field.finish(width=.45,color=ACCENT,closePath=False)
        field.commit()
    # Preserve stroke order, but commit the full drill layer once. Appending a
    # stream to a page for every line becomes quadratic on key matrices.
    marks=p.new_shape()
    for hole in cad["holes"]:
        x,y=xy(hole["x"],hole["y"])
        if not BOX.contains(pdf.Point(x,y)):
            continue
        r=max(1,(hole["drill_x"] or .2)*scale/2)
        h=max(1,(hole["drill_y"] or .2)*scale/2)
        marks.draw_oval((x-r,y-h,x+r,y+h))
        marks.finish(color=INK,width=.8)
        marks.draw_line((x-r-2,y),(x+r+2,y))
        marks.finish(color=DIM,width=.45,closePath=False)
        marks.draw_line((x,y-h-2),(x,y+h+2))
        marks.finish(color=DIM,width=.45,closePath=False)
    if marks.totalcont:
        marks.commit()
    return xy,scale


def export(doc,base,vector=True,*,keywords=None):
    metadata = {"title":base.stem.replace("_"," ").title(),"producer":"OOMP Electronic Projects"}
    if keywords:
        metadata["keywords"] = keywords
    doc.set_metadata(metadata)
    doc.save(str(base.with_suffix(".pdf")),garbage=4,deflate=True,no_new_id=True)
    p=doc[0]
    p.get_pixmap(matrix=pdf.Matrix(2,2)).save(str(base.with_suffix(".png")))
    if vector:
        base.with_suffix(".svg").write_text(p.get_svg_image(text_as_path=False),encoding="utf-8")
