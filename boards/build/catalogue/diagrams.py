"""Rebuild circuit views from reconciled evidence, without reclassifying a project."""
import json
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from pathlib import Path

from boards.board_atlas.files import ROOT, digest, encode, publish
from boards.functional_blocks.catalogue.ledger.working import base,current
from boards.functional_blocks.circuits.working import load_analysis
from boards.functional_blocks.common.working import REPORT
from boards.functional_blocks.examples.working import canonical
from boards.functional_blocks.patterns.identity import technical

OUTPUTS=REPORT/"diagram_hashes.json"
CODE=ROOT/"boards/functional_blocks"


def recipe():
    files=[Path(__file__),CODE/"categories/working.py",CODE/"patterns/identity.py",
           CODE/"examples/working.py",ROOT/"project_config.py",ROOT/"project_config.json",
           CODE/"drawing/working.py",CODE/"catalogue/drawing/working.py",
           CODE/"catalogue/drawing/vector/working.py",ROOT/"boards/presentation/sheet/working.py",
           ROOT/"config/functional_blocks/categories.yaml",ROOT/"config/functional_blocks/example_numbers.json"]
    return digest(b"".join(p.read_bytes() for p in files))


def output_hashes(files):
    return {p.relative_to(ROOT).as_posix():digest(p.read_bytes()) for p in files if p.is_file()}


def protect(previous,actual):
    for path,value in actual.items():
        if path in previous and previous[path]!=value:
            raise ValueError(f"Edited diagram, inspect before replacing {path}")


def draw(job):
    from boards.functional_blocks.catalogue.drawing.working import render
    row,signature,prior=job
    folder=base(row)/"presentation"
    paths=[folder/f"functional_blocks.{ext}" for ext in ("pdf","png")]
    d=load_analysis(row)
    source=signature+row["analysis_sha256"]
    actual=output_hashes(paths)
    if prior.get("source")==source and prior["files"]==actual and len(actual)==2:
        return prior,False
    # The original harvest is immutable. Project the current technical names only
    # into the diagram, keeping the source-specific example addresses in the tables.
    d["pattern_path"]=technical(d["pattern_path"])
    if not d.get("preserve_roles"):
        for block in d["blocks"]:
            block["design_path"]=list(canonical(block["design_path"]))
    content=render(d)
    expected={p.relative_to(ROOT).as_posix():digest(data) for p,data in zip(paths,content,strict=True)}
    if actual!=expected:
        original=prior.get("files") or current(row)["artifacts"]
        protect(original,{k:v for k,v in actual.items() if v!=expected[k]})
        for p,data in zip(paths,content,strict=True):
            publish(p,data)
        if output_hashes(paths)!=expected:raise ValueError(row["short"])
    return {"source":source,"files":expected},actual!=expected


def pilots(rows,signature,prior):
    from boards.functional_blocks.working import PILOTS,WAVE_A,pictures
    from boards.functional_blocks.analysis.working import source
    from boards.functional_blocks.drawing.working import render
    ordered={r["short"]:r for r in rows if r["wave"]=="pilot"}
    if set(ordered)!=set(PILOTS+WAVE_A):raise ValueError("Pilot inventory drift")
    results=[]
    key=sha256(signature.encode())
    for k in PILOTS+WAVE_A:
        r=ordered[k]
        d=load_analysis(r)
        folder,cad,signals,pads,*_=source({"id":r["project_id"]})
        key.update(r["analysis_sha256"].encode())
        key.update(cad["pcb_sha256"].encode())
        key.update((folder/"mcp_assets/schematic/sheets.pdf").read_bytes())
        results.append((d,folder,cad,signals,pads))
    paths=list(pictures(results))
    actual=output_hashes(paths)
    if prior.get("source")==key.hexdigest() and prior["files"]==actual and len(actual)==len(paths):
        return prior
    protect(prior.get("files") or json.loads((REPORT/"outputs.json").read_bytes())["images"],actual)
    render(results)
    hashes=output_hashes(paths)
    if len(hashes)!=len(paths):raise ValueError("Incomplete pilot drawings")
    return {"source":key.hexdigest(),"files":hashes}


def generate(rows):
    signature=recipe()
    saved=json.loads(OUTPUTS.read_bytes()) if OUTPUTS.is_file() else {}
    nonpilot=[r for r in rows if r["wave"]!="pilot"]
    result={"pilots":pilots(rows,signature,saved.get("pilots",{}))}
    jobs=[(r,signature,saved.get(r["short"],{})) for r in nonpilot]
    changed=0
    with ProcessPoolExecutor(3) as pool:
        for i,(row,(record,updated)) in enumerate(zip(nonpilot,pool.map(draw,jobs),strict=True),1):
            result[row["short"]]=record
            changed+=updated
            if i%250==0:
                print(i,"functional diagrams checked,",changed,"updated",flush=True)
    publish(OUTPUTS,encode(result)+"\n")
    print(len(rows),"boards,",changed,"non-pilot drawings updated",flush=True)


if __name__=="__main__":
    from .working import inventory
    generate(inventory(ROOT))
