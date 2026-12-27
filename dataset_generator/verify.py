"""Check packaged bytes, row contracts, split isolation and reconstruction labels."""
from collections import Counter
from io import BytesIO
import json
from pathlib import Path

import pyarrow.parquet as pq
from PIL import Image
from .protocol import validate,point,TOOLS
from .package import sha


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def geometry(r):
    expected=json.loads(r["validation_json"])
    if "removed" not in expected and "original" not in expected:
        return
    fn=r["messages"][-1]["tool_calls"][0]["function"]
    args=json.loads(fn["arguments"])
    if "original" in expected:
        require([[point(q) for q in w] for w in expected["original"]]==[w["points"] for w in args["items"]],"Wire mismatch")
        return
    removed=expected["removed"]
    obs=json.loads(r["messages"][-2]["content"])
    require(args["net_name"]==obs["net"]["name"]==removed[0]["net"],"Wrong net")
    if removed[0]["kind"]=="via":
        v,=removed
        require([args["x_mm"],args["y_mm"]]==v["position"] and args["diameter_mm"]==v["size"]
                and args["drill_diameter_mm"]==v["drill"],"Via mismatch")
        require(not any(it.get("position")==point(v["position"]) for it in obs["items"]),"Via still present")
        return
    def pair(a,b):
        return tuple(sorted((tuple(a),tuple(b))))
    def xy(p):
        return p["x_mm"],p["y_mm"]
    pts=list(map(xy,args["points"]))
    target=sorted(pair(t["start"],t["end"]) for t in removed)
    require(sorted(pair(a,b) for a,b in zip(pts,pts[1:]))==target,"Path mismatch")
    require(all(t["layers"][0]==args["layer"] and t["width"]==args["width_mm"] for t in removed),"Layer or width mismatch")
    for it in obs["items"]:
        if it["kind"]=="Track" and it["layer"]["name"]==args["layer"]:
            require(pair(xy(it["start"]),xy(it["end"])) not in target,"Target still visible")


def verify(root):
    root=Path(root)
    for line in (root/"SHA256SUMS").read_text("utf8").splitlines():
        digest,name=line.split("  ",1)
        require(sha(root/name)==digest,f"Checksum mismatch for {name}")
    stats=json.loads((root/"provenance/build.json").read_bytes())
    require(json.loads((root/"kipilot/tools.json").read_bytes())==list(TOOLS.values()),"Tool snapshot mismatch")
    boards={}
    groups={}
    for line in (root/"provenance/boards.jsonl").read_text("utf8").splitlines():
        b=json.loads(line)
        boards[b["board_id"]]=b
        for field in ("family","repository","schematic_sha256","pcb_sha256"):
            if b[field]:
                require(groups.setdefault(b[field],b["split"])==b["split"],"Design spans splits")
    ids=set()
    counts=Counter()
    n_images=0
    for path in sorted((root/"data").glob("*/*.parquet")):
        for batch in pq.ParquetFile(path).iter_batches(batch_size=48):
            for r in batch.to_pylist():
                require(r["id"] not in ids and r["family"]==boards[r["board_id"]]["family"],"Duplicate or invalid board")
                require(r["split"]==boards[r["board_id"]]["split"]==path.stem.split("-")[0],"Wrong split")
                require(r["subset"]==path.parent.name,"Wrong subset")
                validate(r)
                geometry(r)
                ids.add(r["id"])
                counts[r["task"]]+=1
                for im in r["images"]:
                    with Image.open(BytesIO(im["bytes"])) as image:
                        image.verify()
                    n_images+=1
    require(len(ids)==stats["examples"] and counts==stats["tasks"] and n_images==stats["images"],"Statistics mismatch")
    return stats
