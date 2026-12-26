"""Reduce verified recordings to portable KiPilot call/response examples."""
import hashlib
import json
import shutil
from .working import check_route


def project(entry, folder, name):
    args = entry["arguments"].copy()
    r = entry["result"]
    if "path" in args:
        args["path"] = "C:/KiCadLab/Practice/"+args["path"].split("\\")[-1]
    keep = "ok dry_run error count total truncated requested_specs kinds lib_id document_type_name reference width_mm".split()
    data = {k:r[k] for k in keep if k in r}
    if "saved_filename" in r:
        data["saved_filename"] = "Practice.kicad_pcb"
    if "path" in args and r["ok"]:
        data["path"] = args["path"]
    if "symbol" in r:
        data["symbol"] = dict(pin_count=r["symbol"]["pin_count"],pins=[
            dict(number=p["number"],position={k:p["position"][k] for k in ("x_mm","y_mm")})
            for p in r["symbol"]["pins"]])
    if r.get("placed"):
        data["placed"] = {k:r["placed"][k] for k in ("id","reference","value")}
    if "symbols" in r:
        data["symbols"] = [{k:p[k] for k in ("id","reference","value","position")} for p in r["symbols"]]
    if "nets" in r:
        data["nets"] = [dict(name=p["name"]) for p in r["nets"]]
    if "tracks" in r:
        data["tracks"] = [{k:p[k] for k in ("start","end","width_mm","layer","net")} for p in r["tracks"]]
    out = [entry["tool"],args,data]
    if str(folder.name) in json.dumps(out) or "\\" in json.dumps(out):
        raise ValueError("Nonportable output: "+name)
    return out


def export(labs,pcb,out):
    out.mkdir(parents=True,exist_ok=False)
    traces={}
    for folder in labs:
        receipt=json.loads((folder/"receipt.json").read_bytes())
        for n in ("history.json","net.xml","sheet.png","Practice.kicad_sch"):
            if hashlib.sha256((folder/n).read_bytes()).hexdigest()!=receipt["sha256"][n]:
                raise ValueError(n)
        kind=receipt["circuit"]
        events=[e for e in json.loads((folder/"history.json").read_bytes()) if e["tool"]!="ping_kicad"]
        keys=("unsupported sch_preview sch_new pcb_preview pcb_new hierarchy missing lib_a preview_a "
              "place_a lib_b preview_b place_b symbols edit_preview edit readback wire_preview wire nets "
              "save_sch board_nets empty blocked unchanged save_pcb").split()
        traces[kind]=dict(kicad=receipt["kicad"],checks=receipt["checks"],
            steps={k:project(e,folder,k) for k,e in zip(keys,events,strict=True)})
        shutil.copyfile(folder/"sheet.png",out/(kind+".png"))
    check_route(next(pcb.glob("*.kicad_pcb")))
    events=[e for e in json.loads((pcb/"pcb.json").read_bytes())
            if e["tool"] not in ("ping_kicad","kicad_list_open_documents")]
    traces["editor"]={k:project(e,pcb,k) for k,e in zip(
        ["empty","preview","draw","tracks","save_pcb"],events,strict=True)}
    (out/"recordings.json").write_text(json.dumps(traces,indent=2)+"\n",encoding="utf8")
