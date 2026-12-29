"""Isolated KiCad plots with a common front-view frame and optional net overlays."""
from io import BytesIO
import math
import inspect
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont, ImageOps
import pymupdf

from kicad_agents.kicad_cli import find_kicad_cli
from kicad_agents.geometry import _circle_from_three_points
from mcp_server.storage.working import assets, checked, design, digest, encode, publish, read_json, save, writing
from mcp_server.routing.working import routing

ART = {"functional_blocks":"functional_blocks.png",
       "survey":"survey.png","overview":"contact_sheet.png","dimensions":"images/dimensions_a4.png",
       "pinout":"images/pinout.png","studio":"images/pcb_studio.png","schematic":"images/schematic.png",
       "front":"images/pcb_front.png","back":"images/pcb_back.png","isometric":"images/pcb_isometric.png"}
BG = "#101b25"
FONT = ImageFont.load_default


def layers(report):
    candidates = [name.replace(".SilkS",".Silkscreen") if name.endswith(".SilkS") else name
                  for name in report["layers"]]
    return [name for name in candidates if re.fullmatch(
        r"(?:F|B)\.(?:Cu|Mask|Paste|Silkscreen|Fab|CrtYd)|In[1-9][0-9]?\.Cu|Edge\.Cuts",name)]


def select(report, requested):
    choices = layers(report)
    result = []
    if not 1 <= len(requested) <= 48:
        raise ValueError("Specify layers, copper or all")
    for value in requested:
        name = value.strip()
        if name.endswith(".SilkS"):
            name = name[:-5]+"Silkscreen"
        if name=="all":
            result.extend(choices)
        elif name=="copper":
            result.extend(n for n in choices if n.endswith(".Cu"))
        elif name in choices:
            result.append(name)
        else:
            raise ValueError(f"Unknown layer {name}. Available: {choices}")
    if not result:
        raise ValueError("No supported layers in this PCB")
    return list(dict.fromkeys(result))


def png(image):
    buf = BytesIO()
    image.save(buf,format="PNG")
    return buf.getvalue()


def render(svg, name, board_name):
    raw = svg.read_bytes()
    x,y,w,h = map(float,re.search(rb'viewBox="([^"]+)"',raw)[1].split())
    if not (0 < w <= 10000 and 0 < h <= 10000):
        raise ValueError("Invalid KiCad plot bounds")
    scale = min(1536/w,1160/h)
    width,height = max(1,round(w*scale)),max(1,round(h*scale))
    with pymupdf.open(stream=raw,filetype="svg") as document:
        page = document[0]
        matrix = pymupdf.Matrix(width/page.rect.width,height/page.rect.height)
        pixels = page.get_pixmap(matrix=matrix,colorspace=pymupdf.csGRAY,alpha=False)
    mask = Image.frombytes("L",(pixels.width,pixels.height),pixels.samples).resize((width,height))
    color = {"F.Cu":"#ffb462","B.Cu":"#5de1ed","Edge.Cuts":"#f6f8fb"}.get(
        name,"#d5afff" if ".Cu" in name else "#9de8c6")
    frame = Image.new("RGB",(max(820,width+88),height+164),BG)
    left,top = (frame.width-width)//2,90
    frame.paste(ImageOps.colorize(mask,black=color,white=BG),(left,top))
    d = ImageDraw.Draw(frame)
    d.text((35,21),name,font=FONT(size=30),fill=color)
    d.text((frame.width-35,26),"OOMP   /   FRONT PROJECTION",anchor="ra",font=FONT(size=17),fill="#c6d8e1")
    d.line((35,65,frame.width-35,65),fill="#385365",width=1)
    bar = next((v for v in (100,50,20,10,5,2,1,.5,.2,.1,.05,.01) if v*scale<175),0)
    y0 = top+height+38
    d.text((35,y0),board_name[:49],font=FONT(size=18),fill="#d1e2e9",anchor="lm")
    if bar:
        x1 = frame.width-38
        x0 = x1-bar*scale
        d.line((x0,y0,x1,y0),fill=color,width=3)
        for xx in (x0,x1):
            d.line((xx,y0-6,xx,y0+6),fill=color,width=2)
        d.text((x0-10,y0),f"{bar:g} mm",anchor="rm",font=FONT(size=16),fill="#d1e2e9")
    return png(frame),dict(viewbox_mm=[x,y,w,h],pixel_box=[left,top,width,height],empty=mask.getextrema()[0]==255)


# Cache the pixel recipe independently of CLI filename conventions.
RECIPE = digest((BG + inspect.getsource(png) + inspect.getsource(render)).encode())


def plot(pcb, missing, temp):
    local = temp/"working.kicad_pcb"
    shutil.copyfile(pcb,local)
    pro = checked(pcb.parent,"working.kicad_pro")
    if pro.exists():
        shutil.copyfile(pro,local.with_suffix(".kicad_pro"))
    cmd = [str(find_kicad_cli()),"pcb","export","svg","--mode-multi","--page-size-mode","2",
           "--exclude-drawing-sheet","--black-and-white","--layers",",".join(missing),
           "-o",str(temp),str(local)]
    try:
        result = subprocess.run(cmd,cwd=temp,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=180,
                                creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
    except FileNotFoundError as exc:
        raise ValueError("Install a compatible KiCad CLI or set KICAD_CLI to plot uncached layers") from exc
    if result.returncode:
        raise ValueError("KiCad SVG export failed: "+result.stdout.decode(errors="replace")[-550:])
    # Some KiCad 5 designs preserve the older SilkS/CrtYd suffixes and
    # custom copper names. Only accept files inside the temporary directory.
    drawings = {}
    # KiCad names SVGs after the user-defined layer label when present.
    # Accept only simple labels read from the board's layer table.
    with local.open('r',encoding='utf-8-sig') as handle:
        head=handle.read(65536)
    table=re.search(r'\(layers\s+((?:\s*\(\s*\d+\s+[^()]*\))+)\s*\)',head)
    labels=dict(re.findall(r'\(\s*\d+\s+"([^"]+)"\s+\w+\s+"([\w .+-]+)"\s*\)',table[1])) if table else {}
    for name in missing:
        aliases = [name, name.replace(".Silkscreen",".SilkS"), name.replace(".CrtYd",".Courtyard")]
        aliases.extend({"F.Cu":["Top"],"B.Cu":["Bottom"]}.get(name,[]))
        if name in labels:aliases.append(labels[name])
        for label in aliases:
            path = temp/("working-"+label.replace(".","_")+".svg")
            if path.is_file():
                if path in drawings.values():raise ValueError('Ambiguous layer export '+name)
                drawings[name] = path
                break
        else:
            raise ValueError(f"KiCad did not plot {name}")
    return drawings


def image_key(pcb, report, definition):
    pro = checked(pcb.parent,"working.kicad_pro")
    return dict(pcb_sha256=report["pcb_sha256"], recipe=RECIPE,
                title=definition.get("project_board_name") or definition["project_github_repository"],
                project_sha256=digest(pro.read_bytes()) if pro.exists() else None)


def active_layers(manifest, key):
    return dict(manifest.get("layers",{})) if all(manifest.get(k)==v for k,v in key.items()) else {}


def prepare(base, report, requested, force=False):
    from mcp_server.catalog.working import definition
    names = select(report,requested)
    pcb = design(base)
    output = assets(base)
    file = checked(output,"layers.json")
    key = image_key(pcb, report, definition(base.parent.name))
    with writing(base):
        previous = read_json(file,{})
        files = previous.get("files",{})
        active = active_layers(previous, key)
        missing = []
        for name in names:
            target = f"layers/{name}.png"
            path = checked(output,target)
            if force or name not in active or not path.is_file() or digest(path.read_bytes())!=files.get(target):
                missing.append(name)
        if missing:
            with TemporaryDirectory() as tmp:
                drawings = plot(pcb,missing,Path(tmp))
                if digest(pcb.read_bytes())!=key["pcb_sha256"]:
                    raise ValueError("PCB changed during export. Retry.")
                for name in missing:
                    data,info = render(drawings[name],name,key["title"])
                    target = f"layers/{name}.png"
                    files[target] = publish(output,target,data,files)
                    active[name] = dict(**info,path=target,sha256=files[target])
            save(file,encode(dict(**key,layers=active,files=files,orientation="front projection, Y down")))
    return {n:dict(active[n],generated=n in missing) for n in names}


def overlay(data, meta, features, layer, net):
    """Highlight saved geometry without altering the single-layer plot."""
    items = [f for f in features.get(net,[]) if layer in f["layers"] and f["kind"]!="zone"]
    if not items:
        raise ValueError("No saved tracks, pads or vias on this layer for the exact net name")
    x,y,w,h = meta["viewbox_mm"]
    left,top,width,height = meta["pixel_box"]
    def point(p):
        return (left+(p[0]-x)*width/w, top+(p[1]-y)*height/h)
    with Image.open(BytesIO(data)) as original:
        image = Image.blend(original.convert("RGB"),Image.new("RGB",original.size,BG),.66)
    d = ImageDraw.Draw(image)
    for f in items:
        if "start" in f:
            path = [f["start"],f["end"]]
            if f["kind"]=="arc":
                circle = _circle_from_three_points(f["start"],f["mid"],f["end"])
                if circle:
                    (cx,cy),r = circle
                    a = math.atan2(f["start"][1]-cy,f["start"][0]-cx)
                    step = math.radians(f["sweep_degrees"])/96
                    path = [(cx+r*math.cos(a+i*step),cy+r*math.sin(a+i*step)) for i in range(97)]
                else:
                    path.insert(1,f["mid"])
            d.line([point(p) for p in path],fill="#fbe36b",width=max(3,round(f["width"]*width/w)),joint="curve")
        else:
            px,py = point(f["position"])
            radius = 7 if f["kind"]=="pad" else 4
            d.ellipse((px-radius,py-radius,px+radius,py+radius),outline="#65fff2",width=3)
    d.rectangle((0,0,image.width,63),fill=BG)
    d.text((35,21),layer+"   /   "+net[:34],fill="#fbe36b",font=FONT(size=27))
    return png(image)


def image_with_metadata(base, name, net=None):
    if name in ART:
        if net is not None:
            raise ValueError("Use a copper layer for a net overlay")
        path = checked(base,"presentation", ART[name])
        if not path.is_file():
            raise ValueError("Presentation image unavailable")
        with Image.open(path) as image:
            image.thumbnail((1800,1400))
            return png(image), {}
    report,features = routing(base,details=net is not None)
    name = select(report,[name])[0] if name not in ("all","copper") else name
    if name in ("all","copper"):
        raise ValueError("Choose one layer")
    meta = prepare(base,report,[name])[name]
    data = checked(assets(base),meta["path"]).read_bytes()
    if digest(data)!=meta["sha256"]:
        raise ValueError("Image changed during read. Retry.")
    if net is not None:
        data = overlay(data,meta,features,name,net)
    return data, meta


def image_bytes(base, name, net=None):
    return image_with_metadata(base, name, net)[0]
