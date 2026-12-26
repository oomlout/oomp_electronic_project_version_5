"""Audit and index the combined KiCad publication without running a model or a tool."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import pyarrow.parquet as pq

from boards.training.data import files, digest, read
from dataset_generator.package import write_json, SPLITS
from dataset_generator.protocol import SUBSETS, compact
from dataset_generator.fundamentals.working import SUBSETS as BASIC, validate
from ..working import csv_file

REPO=Path(__file__).resolve().parents[3]
ROOT=REPO/"data_not_in_git/huggingface"
DESIGN=ROOT/"oomp-kicad-design"
DEST=ROOT/"oomp-kicad-curriculum"
SOURCE=REPO/"data_not_in_git/curriculum/hf-source-203337"
LAB=SOURCE/"basics"
PIN="fbc15af61e6356f04cb33c65d5f0093905bdebb7fa15e8deb284421017f27f87"
SECTIONS=(*BASIC,*SUBSETS)


def inventory():
    if digest(SOURCE/"combined.sha256")!=PIN:
        raise ValueError("Wrong course edition")
    for tree,h in [(DESIGN,"235de022ca6172e3c54263c448b242ed90ec5ecfd0bc2f8874e6af59d78db251"),
                   (LAB,"f3c486e1fd0b04badedf939a9b5ea2b79f0c58ef4b7cfa655962a8a6a70dae42")]:
        if digest(tree/"SHA256SUMS")!=h:
            raise ValueError(tree)
        for name,expected in files(tree):
            if digest(tree/name)!=expected:
                raise ValueError(name)
    for d in ("provenance","examples","preview","kipilot"):
        (DEST/d).mkdir(parents=True,exist_ok=True)
    for name in BASIC:
        shutil.copytree(LAB/"data"/name,DEST/"data"/name,dirs_exist_ok=True)
    for src,name in [(SOURCE/"tools.json","kipilot/tools.json"),(LAB/"kipilot/LICENSE.txt","kipilot/LICENSE.txt"),
                     (DESIGN/".gitattributes",".gitattributes")]:
        shutil.copyfile(src,DEST/name)
    manifest={name:h for h,name in (line.split("  ",1) for line in (SOURCE/"combined.sha256").read_text().splitlines())}
    shards={p.relative_to(DEST).as_posix():digest(p) for p in (DEST/"data").glob("*/*.parquet")}
    if shards!={k:v for k,v in manifest.items() if k.startswith("data/")}:
        raise ValueError("Shard inventory differs from course")
    for n in ("kipilot/tools.json","kipilot/LICENSE.txt"):
        if manifest[n]!=digest(DEST/n):
            raise ValueError(n)


def audit():
    inventory()
    out=DEST/"provenance"
    tools={t["function"]["name"] for t in read(DEST/"kipilot/tools.json")}
    groups={r["board_id"]:r["split"] for root in (LAB,DESIGN) for r in map(json.loads,(root/"provenance/boards.jsonl").read_bytes().splitlines())}
    splits=defaultdict(Counter)
    subsets=defaultdict(Counter)
    tasks=defaultdict(Counter)
    menus=Counter()
    calls=Counter()
    shape=Counter()
    diff=Counter()
    widths=Counter()
    origins=Counter()
    images,dialogue=defaultdict(set),defaultdict(set)
    seen=set()
    sensitive=re.compile(r'(?i)(?:[a-z]:[\\/](?:users|gh|od|temp|windows)[\\/]|/home/[^/]+/|hf_[a-z0-9]{25,}|github_pat_|ghp_[a-z0-9]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|https?://(?:localhost|127\.0\.0\.1|192\.168\.|[^/ ]+\.bv[:/]))')
    with (out/"overlap.csv").open("w",encoding="utf8",newline="") as f:
        w=csv.writer(f)
        w.writerow(["id","split","task","match_train_dialogue","match_train_image","match_validation_dialogue","match_validation_image"])
        for split in SPLITS:
            tally=splits[split]
            for path in sorted((DEST/"data").glob("*/"+split+"-*.parquet")):
                for batch in pq.ParquetFile(path).iter_batches(batch_size=96):
                    for r in batch.to_pylist():
                        key,task,subset=r["id"],r["task"],r["subset"]
                        if (key in seen or groups[r["board_id"]]!=split or r["split"]!=split or subset!=path.parent.name
                            or set(r["tool_names"])-tools):
                            raise ValueError(key)
                        seen.add(key)
                        if subset in BASIC:
                            validate(r)
                            origins[json.loads(r["validation_json"])["origin"]]+=1
                        else:
                            origins["design_reconstruction"]+=1
                        msg=r["messages"]
                        text=compact(msg)
                        if sensitive.search(text+r["validation_json"]):
                            raise ValueError(key)
                        shape[len(r["images"])]+=1
                        diff[r["difficulty"]]+=1
                        widths[len(msg)]+=1
                        menus.update(r["tool_names"])
                        for m in msg:
                            for c in m["tool_calls"] or []:
                                name=c["function"]["name"]
                                if name not in r["tool_names"]:
                                    raise ValueError(key)
                                calls[name]+=1
                                tally["calls"]+=1
                        tasks[task][split]+=1
                        subsets[subset][split]+=1
                        tally["rows"]+=1
                        tally["images"]+=len(r["images"])
                        tally["with_images"]+=int(bool(r["images"]))
                        blobs=[sha256(x["bytes"]).digest() for x in r["images"]]
                        record=sha256(text.encode()+b"".join(blobs)).digest()
                        flags=[]
                        for prior in ("train","validation"):
                            earlier=prior!=split and split!="train"
                            flags.extend([int(earlier and prior in dialogue[record]),
                                          int(earlier and any(prior in images[x] for x in blobs))])
                        if any(flags):
                            w.writerow([key,split,task,*flags])
                            tally["flagged"]+=1
                        dialogue[record].add(split)
                        for x in blobs:
                            images[x].add(split)
            print(split,tally,flush=True)
    if len(seen)!=206078 or set(subsets)!=set(SECTIONS):
        raise ValueError("Unexpected population")
    stats=dict(edition=PIN,rows=len(seen),splits=splits,subsets=subsets,origins=origins,
        images_per_record=shape,tool_calls=calls,tools_offered=menus,difficulty=diff,messages=widths,
        unique_pngs=len(images),shared_pngs=sum(len(v)>1 for v in images.values()),
        unique_dialogues_with_images=len(dialogue),cross_split_dialogues_with_images=sum(len(v)>1 for v in dialogue.values()),
        parquet_bytes=sum(p.stat().st_size for p in (DEST/"data").glob("*/*.parquet")))
    write_json(out/"statistics.json",stats)
    csv_file(out/"task_counts.csv",["task",*SPLITS,"total"],
             ((name,*(c[s] for s in SPLITS),sum(c.values())) for name,c in sorted(tasks.items())))
    csv_file(out/"tools.csv",["tool","conversations_offered","calls"],
             ((name,menus[name],calls[name]) for name in sorted(tools)))
    print({k:v for k,v in stats.items() if not isinstance(v,dict)})


if __name__=="__main__":
    audit()
