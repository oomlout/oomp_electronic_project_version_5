"""Run a fixed exercise on private KiCad IPC. Never dispatch a model's output."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

from .session import CLI, HIDDEN, ROOT, Session

BASE = ROOT / "dataset_generator/fundamentals"
CIRCUITS = {"divider": ("R", "R"), "lowpass": ("R", "C"), "highpass": ("C", "R")}


def point(x, y):
    return dict(x_mm=round(x, 3), y_mm=round(y, 3))


def parts(kind, x=50.8, y=50.8, first=1, values=None):
    pair = CIRCUITS[kind]
    if not values:
        values = ["100n" if p == "C" else ("10k" if i == 0 else "4.7k") for i,p in enumerate(pair)]
    return [dict(lib_id="Device:"+p, reference=p+str(first+i), value=values[i],
                 **point(x, y+15.24*i)) for i,p in enumerate(pair)]


def wiring(pair, labels):
    x, y = pair[0]["x_mm"], pair[0]["y_mm"]
    top, bottom = y-3.81, y+19.05
    items = [dict(kind="wire", points=[point(x,a),point(x,b)]) for a,b in
             [(top-5.08,top), (y+3.81,y+7.62), (y+7.62,y+11.43), (bottom,bottom+5.08)]]
    items += [dict(kind="label", text=t, **point(x,v))
              for t,v in zip(labels, (top-5.08,y+7.62,bottom+5.08))]
    return items


def verify(folder, pair, labels):
    for ext in ("pro","sch","pcb"):
        if not (folder/("Practice.kicad_"+ext)).stat().st_size:
            raise ValueError("Missing saved "+ext)
    json.loads((folder/"Practice.kicad_pro").read_bytes())
    for fmt, target, extra in (("netlist","net.xml",["--format","kicadxml"]),("pdf","sheet.pdf",[])):
        subprocess.run([CLI,"sch","export",fmt,*extra,"-o",target,"Practice.kicad_sch"],
                       cwd=folder,check=True,timeout=60,creationflags=HIDDEN)
    root = ET.parse(folder/"net.xml")
    values = {c.get("ref"):c.findtext("value") for c in root.findall("./components/comp")}
    pins = {n.get("name").lstrip("/"):sorted((p.get("ref"),p.get("pin")) for p in n.findall("node"))
            for n in root.findall("./nets/net")}
    a,b = [p["reference"] for p in pair]
    if values != {p["reference"]:p["value"] for p in pair} or pins != {
        labels[0]:[(a,"1")], labels[1]:sorted([(a,"2"),(b,"1")]), labels[2]:[(b,"2")]}:
        raise ValueError((values,pins))
    import pymupdf
    from dataset_generator.views import crop
    with pymupdf.open(folder/"sheet.pdf") as pdf:
        (folder/"sheet.png").write_bytes(crop(pdf,dict(page=1,at_mm=[50.8,58.42])))
    return dict(values=values,pins=pins)


def run(kind):
    pair = parts(kind)
    labels = ["VIN","OUT","RETURN"]
    with Session() as s:
        print("Recording",kind,s.root,flush=True)
        for entry in json.loads((BASE/"tools.json").read_bytes()):
            fn = entry["function"]
            if s.tools[fn["name"]]["inputSchema"] != fn["parameters"]:
                raise ValueError("Schema changed for "+fn["name"])

        def call(name, expect=True, **args):
            reply = s.call("kicad_"+name,**args)
            if reply.get("ok",True) != expect:
                raise ValueError((name,str(reply)[:350]))
            return reply

        call("create_document",False,document_type="project",path=str(s.root/"Practice.kicad_pro"),dry_run=False)
        for doc,ext in (("schematic","sch"),("pcb","pcb")):
            for dry in (True,False):
                call("create_document",document_type=doc,path=str(s.root/("Practice.kicad_"+ext)),dry_run=dry)
        call("sch_get_hierarchy")
        call("lib_get_symbol",False,lib_id="Device:NotARealPart")
        updates = []
        for p in pair:
            sym = call("lib_get_symbol",lib_id=p["lib_id"])["symbol"]
            if [(pin["number"],pin["position"]["x_mm"],pin["position"]["y_mm"]) for pin in sym["pins"]] != [
                    ("1",0,-3.81),("2",0,3.81)]:
                raise ValueError("Library pin positions changed")
            for dry in (True,False):
                r = call("sch_place_symbol_from_library",dry_run=dry,**{k:v for k,v in p.items() if k!="value"})
            updates.append(dict(item_id=r["placed"]["id"],value=p["value"]))
        call("sch_get_symbols")
        for dry in (True,False):
            call("sch_update_items",updates=updates,dry_run=dry)
        call("sch_get_symbols")
        for dry in (True,False):
            call("sch_create_items",items=wiring(pair,labels),dry_run=dry)
        call("sch_get_netlist")
        call("sch_save",dry_run=False)
        call("get_nets")
        call("get_tracks")
        call("create_track_segments",False,points=[point(20,20),point(30,20)],layer="F.Cu",width_mm=.25,dry_run=False)
        if "GetVisibleLayers" not in s.history[-1]["result"].get("error",""):
            raise ValueError("Headless tracking behavior has changed")
        if call("get_tracks")["count"] != 0:
            raise ValueError("Unexpected track")
        call("save_board",dry_run=False)
        (s.root/"history.json").write_text(json.dumps(s.history,indent=2),encoding="utf8")
    checks = verify(s.root,pair,labels)
    receipt = dict(circuit=kind,checks=checks,kicad=s.history[0]["result"]["kicad_version"],
                   sha256={f.name:hashlib.sha256(f.read_bytes()).hexdigest()
                           for f in s.root.iterdir() if f.suffix in (".json",".png",".xml",".kicad_sch",".kicad_pcb",".kicad_pro")})
    (s.root/"receipt.json").write_text(json.dumps(receipt,indent=2),encoding="utf8")
    print("Verified saved components, values and net membership",checks,flush=True)
    return s.root


def route(source):
    with Session(source/"Practice.kicad_pcb") as s:
        print("Private PCB Editor",s.board,flush=True)
        if s.call("kicad_get_tracks")["count"]:
            raise ValueError("Expected empty board")
        for dry in (True,False):
            result = s.call("kicad_create_track_segments",points=[point(20,20),point(30,20)],
                            layer="F.Cu",width_mm=.25,dry_run=dry)
            if not result["ok"] or result["dry_run"] != dry:
                raise ValueError(result)
        if s.call("kicad_get_tracks")["count"] != 1 or not s.call("kicad_save_board",dry_run=False)["ok"]:
            raise ValueError("Track not saved")
        (s.root/"pcb.json").write_text(json.dumps(s.history),encoding="utf8")
    check_route(s.board)
    return s.root


def check_route(board):
    from kicad_agents import sexpr
    segment, = sexpr.children(sexpr.load(board),"segment")
    if (list(map(float,sexpr.values(segment,"start"))) != [20,20]
        or list(map(float,sexpr.values(segment,"end"))) != [30,20]
        or float(sexpr.value(segment,"width")) != .25 or sexpr.value(segment,"layer")!="F.Cu"):
        raise ValueError(segment)
    print("Verified saved F.Cu segment",flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--circuit",choices=CIRCUITS)
    parser.add_argument("--headed",action="store_true",help="Also route a disposable copy in PCB Editor")
    parser.add_argument("--export",type=Path,help="Write a new offline seed directory (requires --headed)")
    opts = parser.parse_args()
    if opts.export and (opts.circuit or not opts.headed):
        parser.error("--export requires all three circuits and --headed")
    labs = [run(name) for name in ([opts.circuit] if opts.circuit else CIRCUITS)]
    if opts.headed:
        pcb = route(labs[0])
        if opts.export:
            from .record import export
            export(labs,pcb,opts.export)
