"""Build the one-page quick reference and contact sheet from existing renders and CAD."""
from io import BytesIO
from collections import Counter
from PIL import Image, ImageOps
from boards.presentation.sheet.working import ACCENT,DIM,INK,PALE,draw_outline,frame,line,mm,pdf,text


def views(presentation):
    for name in ("pcb_studio","pcb_3d_populated","pcb_isometric","pcb_front","pcb_back"):
        path = presentation/"images"/(name+".png")
        if path.is_file() and path.stat().st_size:
            yield name,path
    for name in ("board","board_bottom","board_mechanical"):
        path = presentation/"data/generated_data/src"/(name+".png")
        if path.is_file() and path.stat().st_size:
            yield name,path


def jpeg(path, size):
    with Image.open(path) as image:
        image.thumbnail(size,Image.Resampling.LANCZOS)
        canvas=Image.new("RGB",image.size,"white")
        image=image.convert("RGBA")
        canvas.paste(image,mask=image.getchannel("A"))
        buf=BytesIO()
        canvas.save(buf,format="JPEG",quality=91)
        return buf.getvalue()


def draw(info,source,out):
    doc=pdf.open()
    cad=info["cad"]
    p=frame(doc,info,"Board reference")
    hero=next(views(source),None)
    if hero:
        p.insert_image((31,81,488,408),stream=jpeg(hero[1],(1100,820)))
    elif cad["status"]=="ready":
        draw_outline(p,cad,(62,97,458,380))
    else:
        text(p,33,177,"Outline unavailable",17,DIM)
    line(p,505,66,505,424,PALE)
    text(p,523,96,"Board data",15,INK,"hebo")
    components=cad["components"]
    matches=sum(bool(c["oomp_id"]) for c in components)
    connectors=Counter(row["reference"] for row in cad.get("pins",[]))
    rows=[("PCB outline",mm(cad.get("width"))+" x "+mm(cad.get("height"))+" mm"),
          ("Thickness",mm(cad.get("thickness"))+" mm"),
          ("Mechanical drills",len(cad["holes"]) if "holes" in cad else "Unknown"),
          ("Connector pads",len(cad["pins"]) if "pins" in cad else "Unknown"),
          ("OOMP matches",f"{matches} / {len(components)} footprints")]
    field=cad.get("prototyping")
    if field:
        rows[-1]=("Isolated plated holes",len(field))
    for i,(label,value) in enumerate(rows):
        y=126+25*i
        text(p,523,y,label,10,DIM)
        text(p,808,y,value,11,INK,"hebo",160,"right")
        line(p,523,y+7,808,y+7,PALE,.55)
    text(p,523,267,"Prototyping field" if field else "Connector index",13,INK,"hebo")
    for i,(ref,n) in enumerate(connectors.most_common(8)):
        x=523+(i//4)*143
        y=291+(i%4)*20
        text(p,x,y,ref,10,ACCENT,"hebo",69)
        text(p,x+70,y,f"{n} pads",9.6,DIM)
    if field:
        text(p,523,292,"Each plated hole is on its own net.",10,DIM)
        text(p,523,311,"No connector pin assignments or schematic.",10,DIM)
    elif not connectors:
        text(p,523,292,"No connector pads identified",10,DIM)
    if len(connectors)>8:
        text(p,523,375,f"{len(connectors)-8} more in the pin guide",9,DIM)
    if not field:
        text(p,523,404,"Pin numbers and positions follow the PCB.",10,DIM)
    line(p,17,425,825,425)
    text(p,32,451,"Source design",11,INK,"hebo")
    text(p,32,475,info["project_file_path"],11,ACCENT,"cour",772)
    text(p,32,503,"AI-assisted CAD reference. Verify orientation, clearances and signal functions on the actual board.",10,DIM)
    doc.save(str(out/"board_reference.pdf"),deflate=True,no_new_id=True)
    p.get_pixmap(matrix=pdf.Matrix(1.65,1.65)).save(str(out/"contact_sheet.png"))
    if cad["status"]=="ready":
        for name in ("dimensions_a4","pinout"):
            with pdf.open(out/"images"/(name+".pdf")) as sheet:
                doc.insert_pdf(sheet)
    doc.save(str(out/"contact_sheet.pdf"),deflate=True,garbage=4,no_new_id=True)
    survey(doc, source, out, len(cad.get("holes", [])))
    doc.close()


def survey(doc, source, out, holes):
    """Show one page of each kind, even when a drill schedule spans several pages."""
    sheet = Image.new("RGB",(1212,862),"#dee4e6")
    pages = [0, 1, 1 + max(1, (holes + 16)//17)] if len(doc) > 1 else [0]
    for i, page in enumerate(pages):
        pix=doc[page].get_pixmap(matrix=pdf.Matrix(.7,.7))
        sheet.paste(Image.frombytes("RGB",(pix.width,pix.height),pix.samples),(9+603*(i%2),9+428*(i//2)))
    hero = next(views(source),None)
    panel = next(((name,path) for name,path in views(source) if name in ("board","pcb_front","pcb_back")),hero)
    if panel:
        with Image.open(BytesIO(jpeg(panel[1],(589,416)))) as im:
            sheet.paste(ImageOps.pad(im,(589,416),color="white"),(612,437))
    sheet.save(out/"survey.png")


def previews(source,out):
    folder=out/"previews"
    folder.mkdir(exist_ok=True)
    images = list(views(source))+[(path.stem,path) for path in (out/"images").glob("*.png")]
    images.extend((path.stem,path) for path in out.glob("*.png"))
    for key,path in images:
        with Image.open(path) as im:
            im.thumbnail((536,390),Image.Resampling.LANCZOS)
            im.save(folder/(key+".webp"),quality=86,method=3)
