"""A4 guide pages. Coordinates are saved front projections, never mirrored."""
from pathlib import Path
import json
import io
import math
import pymupdf as pdf
from PIL import Image
from boards.presentation.sheet.working import (ACCENT, DIM, INK, LIGHT, PALE, WHITE,
                                                draw_outline, frame, line, text)
from .evidence import collect
from .files import ATLAS, CONFIG, DEFS, REPORT, base, digest, encode, load, publish

COLORS = [ACCENT, (.78, .28, .09), (.28, .32, .71), (.64, .15, .42), (.29, .48, .1)]
BOX = (61, 131, 510, 456)


def panel(page, label, note, hint):
    text(page, 36, 94, label, 13, ACCENT, "hebo", 478)
    line(page, 536, 82, 536, 510, PALE)
    text(page, 36, 495, note, 10, INK, "hebo", 482)
    text(page, 36, 511, hint, 9, DIM, width=482)


def label(page, x, y, name, color):
    w = max(11, 3.2*len(name)+4)
    page.draw_rect((x-w, y-8, x+w, y+8), color=WHITE, fill=color, width=.9)
    text(page, x, y+3, name, 9, WHITE, "hebo", align="center")


def pad_shape(page, pad, xy, scale, color):
    x, y = xy(pad["position"])
    w, h = [max(1.2, d*scale/2) for d in pad["size"]]
    if pad["shape"] == "circle":
        page.draw_circle((x, y), w, color=WHITE, fill=color, width=.4)
    else:
        a = math.radians(pad.get("rotation", 0))
        page.draw_polyline([(x+i*math.cos(a)+j*math.sin(a), y-i*math.sin(a)+j*math.cos(a))
                            for i, j in [(-w,-h), (w,-h), (w,h), (-w,h)]],
                           color=WHITE, fill=color, width=.4, closePath=True)
    if pad.get("drill"):
        page.draw_circle((x, y), max(.6, pad["drill"]["size"][0]*scale/2),
                         color=DIM, fill=WHITE, width=.4)


def layout(page, cad, by_ref, highlight, tracks=None):
    project, scale = draw_outline(page, cad, BOX)
    ox, oy = cad["origin"]

    def xy(point):
        return project(point[0]-ox, point[1]-oy)

    for ref, pads in by_ref.items():
        for pad in pads:
            pad_shape(page, pad, xy, scale, PALE)
    for net, (color, segments) in (tracks or {}).items():
        for seg in segments:
            if seg["kind"] == "segment" and seg["net"] == net:
                page.draw_line(xy(seg["start"]), xy(seg["end"]), color=color,
                               width=max(.9, min(3, seg["width"]*scale)), stroke_opacity=.74,
                               dashes="[4 2] 0" if "B.Cu" in seg["layers"] else None)
    # In a front projection the rear battery contacts must sit behind the IC.
    colored = [(color, pad) for color, pads in highlight for pad in pads]
    for color, pad in sorted(colored, key=lambda pair: "F.Cu" in pair[1]["layers"]):
        pad_shape(page, pad, xy, scale, color)
    return xy, scale


def identify(page, cad, by_ref, parts):
    panel(page, "01    /    Component locations", "Front projection   /   both faces   /   reference at pad-group centre",
          "Markers identify pad groups. Pad shapes are simplified. B denotes a back-mounted part.")
    colors = {ref: COLORS[i % len(COLORS)] for i, ref in enumerate(sorted(parts))}
    xy, _ = layout(page, cad, by_ref, [(color, by_ref[ref]) for ref, color in colors.items()])
    text(page, 555, 94, "REF       FACE     BOM VALUE OR FOOTPRINT", 9, DIM, "hebo")
    placed = []
    for i, (ref, color) in enumerate(colors.items()):
        points = [xy(p["position"]) for p in by_ref[ref]]
        x, y = (sum(v)/len(points) for v in zip(*points))
        options = [(x, y)] + [(x+d*math.cos(a*math.pi/4), y+d*math.sin(a*math.pi/4))
                              for d in range(20, 121, 10) for a in range(8)]
        u, v = next((u, v) for u, v in options if 55 < u < 514 and 118 < v < 472 and
                    all(abs(u-h) > 38 or abs(v-k) > 18 for h, k in placed))
        placed.append((u, v))
        if (u, v) != (x, y):
            line(page, x, y, u, v, color, 1.3)
            page.draw_circle((x, y), 2, color=color, fill=WHITE)
        label(page, u, v, ref, color)
        row = 117+i*25
        c = parts[ref]
        label(page, 572, row, ref, color)
        text(page, 612, row+3, c["side"][0].upper(), 10, DIM, "hebo")
        text(page, 634, row+3, c.get("value") or c["footprint"].split(":")[-1], 10, INK, width=172)
    text(page, 555, 493, f"{len(parts)} of {len(cad['components'])} BOM rows located", 10, ACCENT, "hebo")
    if "ADXL345" in page.get_text():
        text(page, 555, 511, "Check U1 marking against project name.", 9, DIM)


def overlay(page, cad, by_ref, agreed, features, nets, power):
    panel(page, "02    /    Supply and return labels" if power else "03    /    Communication labels",
          "Front projection    /    solid front tracks    /    dashed back tracks",
          "Saved straight segments only. Vias, arcs and zone fills omitted. No continuity or direction implied.")
    tracks = {n: (COLORS[i % len(COLORS)], features[n]) for i, n in enumerate(nets)}
    layout(page, cad, by_ref, [(tracks[n][0], agreed[n]) for n in nets], tracks)
    text(page, 555, 94, "MATCHED PADS    /    REFERENCE . NUMBER", 9, DIM, "hebo")
    for i, n in enumerate(nets):
        pads = agreed[n]
        y = 124+85*i
        color = tracks[n][0]
        line(page, 555, y-4, 575, y-4, color, 4)
        text(page, 584, y, n, 13, color, "hebo")
        text(page, 803, y, f"{len(pads)} pads", 10, DIM, align="right")
        tokens = sorted(f"{p['reference']}.{p['number']}" for p in pads)
        for j in range(0, min(len(tokens), 15), 5):
            text(page, 555, y+18+14*(j//5), "  ".join(tokens[j:j+5]), 9, INK, "cour", 250)
        if len(tokens) > 15:
            text(page, 555, y+61, "Full list in evidence.json", 8, DIM)
    text(page, 555, 489, "Net names copied from CAD", 11, ACCENT, "hebo")
    text(page, 555, 507, "Roles inferred. Check levels and pin functions.", 9, DIM)


def schematic(page, sheets, refs, agreed, nets):
    panel(page, "04    /    Schematic detail   ·   sheet 1", "Highlighted references match the saved sheet text.",
          "Cropped vector view. Consult the full sheet for off-page signals and annotations.")
    with pdf.open(stream=sheets, filetype="pdf") as doc:
        src = doc[0]
        marks = [(v[4], pdf.Rect(v[:4])) for v in src.get_text("words") if v[4] in refs]
        if not marks:
            raise ValueError("No reference anchors on sheet")
        clip = pdf.Rect(marks[0][1])
        for _, rect in marks:
            clip |= rect
        clip = (clip + (-80, -61, 122, 107)) & src.rect
        box = pdf.Rect(35, 109, 519, 474)
        ratio = min(box.width/clip.width, box.height/clip.height)
        x, y = 277-clip.width*ratio/2, 291-clip.height*ratio/2
        dest = pdf.Rect(x, y, x+clip.width*ratio, y+clip.height*ratio)
        page.show_pdf_page(dest, doc, 0, clip=clip)
        for _, rect in marks:
            page.draw_rect((rect * clip.torect(dest))+(-2,-1,2,1), color=ACCENT,
                           fill=(1,.84,.1), fill_opacity=.32, width=1.2)
    text(page, 555, 94, "CROSS-REFERENCE    /    PIN LABELS", 9, DIM, "hebo")
    for i, ref in enumerate(sorted({r for r, _ in marks})[:6]):
        y = 125+i*60
        text(page, 555, y, ref, 12, ACCENT, "hebo")
        labels = [str(p["number"])+" = "+n for n in nets for p in agreed[n] if p["reference"] == ref]
        for j in (0, 3):
            text(page, 555, y+15+j*5, "   ".join(labels[j:j+3]), 9, INK, width=249)
    text(page, 555, 502, "Selected matches only. See evidence.json.", 9, DIM)
    return sorted({r for r, _ in marks})


def detail(page, cad, by_ref, agreed, pairs, parts):
    panel(page, "05    /    Decoupling candidates", "Front detail   /   shared supply and GND pads",
          "Distances are straight pad-centre separations. They do not measure trace length or loop area.")
    nets = sorted({rail for _, rail, _ in pairs}) + ["GND"]
    refs = {r for cap, _, ic in pairs for r in (cap, ic)}
    highlights = [(COLORS[i], [p for p in agreed[n] if p["reference"] in refs]) for i, n in enumerate(nets)]
    crop = pdf.open()
    drawing = crop.new_page(width=842, height=595)
    foreground = {ref: pads for ref, pads in by_ref.items()
                  if ref in refs or parts.get(ref, {}).get("side") != "back"}
    xy, scale = layout(drawing, cad, foreground, highlights)
    points = [xy(p["position"]) for _, pads in highlights for p in pads]
    xs, ys = zip(*points)
    margin = max(13, scale * 1.3)
    clip = pdf.Rect(min(xs)-margin, min(ys)-margin, max(xs)+margin, max(ys)+margin)
    clip &= pdf.Rect(33,105,523,480)
    ratio = min(10, 470/clip.width, 350/clip.height)
    w, h = clip.width*ratio/2, clip.height*ratio/2
    dest = pdf.Rect(278-w, 293-h, 278+w, 293+h)
    transform = clip.torect(dest)
    page.show_pdf_page(dest, crop, 0, clip=clip)
    crop.close()
    def zoom(point):
        return pdf.Point(*xy(point)) * transform
    text(page, 555, 94, "CAPACITOR    /    SHARED RAIL    /    IC", 9, DIM, "hebo")
    for i, (cap, rail, ic) in enumerate(pairs[:5]):
        y = 122+i*64
        color = COLORS[nets.index(rail)]
        text(page, 555, y, f"{cap}   {parts[cap]['value']}    /    {rail}    /    {ic}", 12, color, "hebo")
        distance, a, b = min(((math.dist(a["position"], b["position"]), a, b)
                             for a in agreed[rail] for b in agreed[rail]
                             if a["reference"] == cap and b["reference"] == ic), key=lambda v: v[0])
        text(page, 555, y+18, f"{cap}.{a['number']}    to    {ic}.{b['number']}     {distance:.2f} mm", 10, INK)
        text(page, 555, y+33, "Closest supply pads in this pair", 9, DIM)
        page.draw_line(zoom(a["position"]), zoom(b["position"]), color=INK, dashes="[2 3] 0", width=1)
    for i, n in enumerate(nets):
        label(page, 579+i*73, 446, n, COLORS[i])
    for ref in sorted(refs):
        pts = [zoom(p["position"]) for _, pads in highlights for p in pads if p["reference"] == ref]
        x, y = (sum(v)/len(pts) for v in zip(*pts))
        label(page, x, max(109, y-16), ref, INK)
    warning = ("22pF as drawn. Check value and role." if any(parts[c]["value"] == "22pF" for c, _, _ in pairs)
               else "Shared nets suggest a possible role.")
    text(page, 555, 472, warning, 10, ACCENT, "hebo")
    text(page, 555, 490, "Check value, package and the IC data sheet.", 9, DIM)
    text(page, 555, 507, "Dotted rulers show separation only.", 9, DIM)


def guide(key, redraw=False):
    info, features, by_ref, agreed, parts, sheets, ev = collect(key)
    from boards.presentation.sheet import working as sheet
    out = base(key)/ATLAS
    recipe = [digest(p.read_bytes()) for p in [Path(__file__), Path(sheet.__file__),
              Path(__file__).with_name("evidence.py"), Path(__file__).with_name("survey.py")]]
    recipe += [digest((DEFS/key/"working.yaml").read_bytes()), pdf.VersionBind, ev["sha256"]]
    ev["recipe"] = digest(encode(recipe).encode())
    prior = json.loads((out/"evidence.json").read_bytes()) if (out/"evidence.json").is_file() else {}
    if not redraw and prior.get("recipe") == ev["recipe"] and (out/"guide.pdf").is_file() and (out/"thumb.png").is_file():
        data = (out/"guide.pdf").read_bytes()
        if (digest(data) == prior.get("pdf_sha256")
                and digest((out/"thumb.png").read_bytes()) == prior.get("thumb_sha256")):
            print(key, "unchanged")
            return data
    info.update(id=key, title=info.get("title") or info["project_board_name"])
    cad = info["cad"]
    pairs = ev["candidate_capacitor_rail_ic"]
    titles = ["Component identification", "Power map", "Bus overlay", "Annotated schematic", "Decoupling detail"]
    selected = [True, bool(ev["rails"]), bool(ev["signals"]), True, bool(pairs)]
    ev["views"] = {}
    with pdf.open() as doc:
        for i, title in enumerate(titles):
            if not selected[i]:
                ev["views"][title] = "not applicable"
                continue
            p = frame(doc, info, title, len(doc)+1, sum(selected))
            ev["views"][title] = len(doc)
            if i == 0:
                identify(p, cad, by_ref, parts)
            elif i in (1, 2):
                overlay(p, cad, by_ref, agreed, features, ev["rails" if i == 1 else "signals"], i == 1)
            elif i == 3:
                refs = {r for cap, _, ic in pairs for r in (cap, ic)}
                ev["sheet_anchors"] = schematic(p, sheets, refs or parts, agreed, ev["rails"] + ev["signals"])
            else:
                detail(p, cad, by_ref, agreed, pairs, parts)
        pdfdata = doc.tobytes(garbage=4, deflate=True, no_new_id=True)
        ev["pdf_sha256"] = digest(pdfdata)
        thumb = doc[0].get_pixmap(matrix=pdf.Matrix(.45,.45)).tobytes("png")
        ev["thumb_sha256"] = digest(thumb)
        changed = [publish(out/name, data) for name, data in (("guide.pdf", pdfdata),
                   ("thumb.png", thumb), ("evidence.json", encode(ev)+"\n"))]
        print(key, ev["views"], ev["sheet_anchors"], "changes", sum(changed))
        return pdfdata


def pilot():
    keys = load(CONFIG/"pilot.yaml")
    if len(set(keys)) != 5 or len(keys) != 5:
        raise ValueError("Expected the five pilot IDs")
    sheet = Image.new("RGB", (5*420, len(keys)*300), "#d1ddda")
    for i, key in enumerate(keys):
        with pdf.open(stream=guide(key), filetype="pdf") as doc:
            for j, page in enumerate(doc):
                pix = page.get_pixmap(matrix=pdf.Matrix(.49,.49))
                sheet.paste(Image.frombytes("RGB", (pix.width, pix.height), pix.samples), (420*j+3,300*i+4))
    data = io.BytesIO()
    sheet.save(data, "PNG")
    print("Contact sheet changed", publish(REPORT/"contact.png", data.getvalue()))
