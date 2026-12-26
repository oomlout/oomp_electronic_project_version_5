"""Full pass over the native Parquet rows. Never modify a training release."""
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
import json
import re
from pathlib import Path

from PIL import Image
import pyarrow.parquet as pq

from dataset_generator.protocol import compact, validate
from dataset_generator.verify import geometry, require


def audit(root):
    root=Path(root)
    boards={x["board_id"]:x for x in map(json.loads,(root/"provenance/boards.jsonl").read_text("utf8").splitlines())}
    totals=json.loads((root/"provenance/build.json").read_bytes())
    splits=defaultdict(Counter)
    tasks=defaultdict(Counter)
    sub=defaultdict(Counter)
    levels=Counter()
    tools=Counter()
    widths=Counter()
    shape=Counter()
    rows=Counter()
    grouping=defaultdict(dict)
    image_hashes=defaultdict(set)
    dialogues=defaultdict(set)
    sensitive=re.compile(r'(?i)(?:[a-z]:[\\/](?:users|gh|od|temp|windows)[\\/]|/home/[^/]+/|hf_[a-z0-9]{25,}|github_pat_|ghp_[a-z0-9]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|https?://(?:localhost|127\.0\.0\.1|192\.168\.|[^/ ]+\.bv[:/]))')
    for k,v in boards.items():
        require(not sensitive.search(compact(v)),k)
        for field in ("repository","family","pcb_sha256","schematic_sha256"):
            key=v[field].casefold()
            require(grouping[field].setdefault(key,v["split"])==v["split"],"Split overlap for "+field)
    seen=set()
    example=None
    for path in sorted((root/"data").glob("*/*.parquet")):
        part=pq.ParquetFile(path)
        for batch in part.iter_batches(batch_size=64):
            for r in batch.to_pylist():
                validate(r)
                geometry(r)
                uid=r["id"]
                b=boards[r["board_id"]]
                task,split,subset=r["task"],r["split"],r["subset"]
                require(uid not in seen and b["family"]==r["family"] and split==b["split"]==path.stem.split("-")[0] and subset==path.parent.name,uid)
                seen.add(uid)
                rows[r["board_id"]]+=1
                levels[r["difficulty"]]+=1
                sub[subset][split]+=1
                tasks[task][split]+=1
                splits[split]["rows"]+=1
                splits[split]["images"]+=len(r["images"])
                splits[split]["with_images"]+=int(bool(r["images"]))
                shape[len(r["images"])]+=1
                msg=r["messages"]
                serialized=compact(msg)
                require(not sensitive.search(serialized+r["validation_json"]),uid)
                key=sha256(serialized.encode())
                for im in r["images"]:
                    blob=im["bytes"]
                    require(not im["path"] and blob.startswith(b"\x89PNG"),uid)
                    with Image.open(BytesIO(blob)) as img:
                        img.load()
                        require(img.format=="PNG",uid)
                    h=sha256(blob).digest()
                    image_hashes[h].add(split)
                    key.update(h)
                dialogues[key.digest()].add(split)
                for m in msg:
                    for c in m["tool_calls"] or []:
                        tools[c["function"]["name"]]+=1
                        splits[split]["calls"]+=1
                widths[len(msg)]+=1
                if not example and task=="route_gap" and split=="train" and len(r["images"])==2 and json.loads(r["validation_json"])["assignment"]=="renamed" and len(msg)==9:
                    example=uid
    require(len(seen)==totals["examples"] and sub==totals["subsets"],"Unexpected example counts")
    require(sum(v["images"] for v in splits.values())==totals["images"],"Image count mismatch")
    require({k:sum(v.values()) for k,v in tasks.items()}==totals["tasks"],"Task totals mismatch")
    return dict(splits=splits,subsets=sub,tasks=tasks,tools=tools,difficulty=levels,images_per_record=shape,
        message_counts=widths,groups={k:len(v) for k,v in grouping.items()},board_rows=rows,
        unique_pngs=len(image_hashes),shared_pngs=sum(len(v)>1 for v in image_hashes.values()),
        unique_dialogues_with_images=len(dialogues),cross_split_dialogues_with_images=sum(len(v)>1 for v in dialogues.values()),
        preview_candidate=example)


if __name__=="__main__":
    import sys
    result=audit(Path(sys.argv[1]))
    Path(sys.argv[2]).write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf8")
    print({k:v for k,v in result.items() if k not in ("board_rows","tasks","tools","subsets")})
