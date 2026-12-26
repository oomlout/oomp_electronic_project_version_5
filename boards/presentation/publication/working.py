"""Publish only the managed reference files and preserve other board outputs."""
import json
from hashlib import sha256
from pathlib import Path
from kicad_agents.work_queue import save_json,load_json

START = "<!-- oomp:reference:start -->"
END = "<!-- oomp:reference:end -->"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def add_links(content, files, array=None):
    if START in content:
        prefix,tail = content.split(START,1)
        if END not in tail:
            raise ValueError("Incomplete reference markers")
        content=prefix.rstrip()+"\n\n"+tail.split(END,1)[1].lstrip()
    if not files:
        return content
    media="oomp_normalized/presentation/"
    line=[START,"## Board reference",""]
    links=[("Printable A4","board_reference.pdf"),("All sheets","contact_sheet.pdf"),
           ("Dimensions","images/dimensions_a4.pdf"),("Connector guide","images/pinout.pdf"),
           ("Pin table","pinout.csv"),("Parts list","bom.csv"),("Survey","survey.png")]
    if array:
        links=[("Via map" if name=="Connector guide" else name,file) for name,file in links
               if name not in ("Pin table","Parts list")]
    line.append(" · ".join([f"[{name}]({media}{file})" for name,file in links if file in files]+["[AI notes](README_AI.md)"]))
    note = "AI-assisted CAD reference. Check connector functions and orientation against the hardware."
    if array:
        sheet = ("The supplied schematic has no parts or nets." if array.get("empty_schematic")
                 else "No schematic was supplied.")
        note = f"AI-assisted PCB reference with {array['vias']:,} isolated plated holes. {sheet}"
    line+=["",note,""]
    cells=[]
    for name,stem in (("Overview","contact_sheet"),("Dimensions","dimensions_a4"),("Via map" if array else "Pinout","pinout")):
        if f"previews/{stem}.webp" in files:
            target=("images/" if stem!="contact_sheet" else "")+stem+".png"
            cells.append(f'[![{name}]({media}previews/{stem}.webp)]({media}{target})')
    if cells:
        line+=["| "+" | ".join(["Board","Drawing","Via map" if array else "Connectors"][:len(cells)])+" |",
               "| "+" | ".join([":---:"]*len(cells))+" |","| "+" | ".join(cells)+" |"]
    line.append(END)
    first,sep,rest=content.partition("\n## ")
    return first.rstrip()+"\n\n"+"\n".join(line)+"\n"+("\n"+sep+rest if sep else "")


def write_notes(board,info,files):
    cad=info["cad"]
    source=f"../../config/part_details/{board.name}/working.yaml"
    ai=board/"README_AI.md"
    body=[f"# {info['title']}","",f"[Definition]({source}) · [Board](README.md)","",
          f"Run `action_generate_board_assets.bat {board.name}` from the project root.",
          "","The definition owns the original source files. The generated CAD section is rebuilt from the PCB.",
          "Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.",
          "",f"CAD status · {cad['status']}"]
    if cad.get("pcb"):
        body += ["",f"[PCB](oomp_normalized/{cad['pcb']}) · SHA-256 `{cad['pcb_sha256']}`",
                 "",f"Match evidence · {cad['match_source']}. Candidate IDs remain unverified.",
                 "","Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. "
                 "The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. "
                 "Use the CAD for tolerances and exact milling geometry."]
    if cad.get("reason"):
        body+=["",cad["reason"]]
    if files:
        body+=["","[Generated file hashes](oomp_normalized/generated_reference.json)"]
    old=ai.read_text(encoding="utf-8") if ai.is_file() else ""
    block=START+"\n"+"\n".join(body)+"\n"+END
    if START in old and END in old:
        text=old.partition(START)[0]+block+old.partition(END)[2]
    else:
        text=(old.rstrip()+"\n\n" if old else "")+block+"\n"
    if old!=text:
        ai.write_bytes(text.encode())
    path=board/"README.md"
    old=path.read_text(encoding="utf-8") if path.exists() else ""
    if not old:
        old=f"# {info['title']}\n\n[Definition]({source}) · [AI notes](README_AI.md)\n"
        if cad.get("reason"):
            old+="\n"+cad["reason"]+"\n"
    text=add_links(old,files,info.get("project_eagle_via_array")) if files else old
    if not path.is_file() or path.read_text(encoding="utf-8")!=text:
        path.write_bytes(text.encode())
        return True
    return False


def publish(board,stage,info,signature):
    norm=board/"oomp_normalized"
    folder=norm/"presentation"
    manifest=norm/"generated_reference.json"
    previous=load_json(manifest,{}).get("files",{})
    files={p.relative_to(stage).as_posix():digest(p) for p in sorted(stage.rglob("*")) if p.is_file()}
    for name in previous.keys() | files.keys():
        path=folder/name
        if not path.resolve().is_relative_to(folder.resolve()):
            raise ValueError(f"Invalid reference asset: {path}")
        if path.exists() and digest(path) not in (previous.get(name),files.get(name)):
            raise RuntimeError(f"Edited reference asset: {path}")
    ledger=board/"data_not_in_git/published_sha256.json"
    state=load_json(ledger,{})
    managed=state.setdefault("presentation",{})
    for name in files:
        path=folder/name
        path.parent.mkdir(exist_ok=True,parents=True)
        if not path.exists() or digest(path)!=files[name]:
            (stage/name).replace(path)
        managed[name]=files[name]
    for name in previous.keys()-files.keys():
        (folder/name).unlink(missing_ok=True)
        managed.pop(name,None)
    save_json(manifest,dict(signature=signature,files=files))
    if write_notes(board,info,files):
        state["README.md"]=digest(board/"README.md")
    save_json(ledger,state)
