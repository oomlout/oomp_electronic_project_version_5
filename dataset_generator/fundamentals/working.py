"""Build a separate local release. No network, running MCP or LLM required."""
import argparse
from collections import Counter
import json
from pathlib import Path
import shutil
import time

import yaml
from dataset_generator.package import Shards, SPLITS, sha, write_json
from dataset_generator.protocol import compact
from .examples import HERE, TOOLS, recorded, scenario

SUBSETS=("fundamentals","starter_workflows")
LOCAL=HERE.parents[1]/"data_not_in_git"/"curriculum"


def validate(row):
    msgs=row["messages"]
    if [m["role"] for m in msgs]!=["system","user"]+["assistant","tool"]*((len(msgs)-3)//2)+["assistant"]:
        raise ValueError(row["id"])
    if msgs[1]["content"].count("<image>")!=len(row["images"]) or not msgs[-1]["content"]:
        raise ValueError(row["id"])
    known=set()
    for i in range(2,len(msgs)-1,2):
        c,=msgs[i]["tool_calls"]
        fn=c["function"]
        result=msgs[i+1]
        if c["id"]!=result["tool_call_id"] or fn["name"] not in row["tool_names"]:
            raise ValueError(row["id"])
        args=json.loads(fn["arguments"])
        obs=json.loads(result["content"])
        for update in args.get("updates",[]):
            if update["item_id"] not in known:
                raise ValueError("Unobserved ID")
        for sym in obs.get("symbols",[])+([obs["placed"]] if obs.get("placed") else []):
            known.add(sym["id"])
        if "points" in args:
            track,=obs["tracks"]
            if (track["width_mm"]!=args["width_mm"] or track["layer"]["name"]!=args["layer"]
                or any(any(p[k]!=track[key][k] for k in ("x_mm","y_mm"))
                       for p,key in zip(args["points"],("start","end"),strict=True))):
                raise ValueError("Track mismatch")


def checksums(root):
    names=sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p.name!="SHA256SUMS")
    (root/"SHA256SUMS").write_text("".join(sha(root/n)+"  "+n+"\n" for n in names),encoding="utf8",newline="\n")


def build(root,projects,seed=HERE/"seed"):
    if projects<10:
        raise ValueError("Use at least 10 scenarios for grouped splits")
    traces=json.loads((seed/"recordings.json").read_bytes())
    root.mkdir(parents=True,exist_ok=False)
    (root/"provenance").mkdir()
    (root/"kipilot").mkdir()
    shutil.copyfile(HERE/"tools.json",root/"kipilot/tools.json")
    shutil.copyfile(HERE.parent/"kipilot/LICENSE.txt",root/"kipilot/LICENSE.txt")
    shutil.copyfile(HERE.parent/"loader.py",root/"loader.py")
    shutil.copytree(seed,root/"preview")
    out=Shards(root,validate,SUBSETS)
    groups={}
    origins=Counter()
    for i in range(-1,projects):
        for row in (recorded(traces,seed) if i<0 else scenario(i,traces)):
            key=row["board_id"]
            group=groups.setdefault(key,dict(board_id=key,split=row["split"],repository="local-kicad-practice"))
            if group["split"]!=row["split"]:
                raise ValueError(key)
            origins[json.loads(row["validation_json"])["origin"]]+=1
            out.add(row)
        if (i+1)%100==0:
            print(f"Practice projects {i+1}/{projects} | {len(out.ids)} examples",flush=True)
    stats=out.finish()
    stats.update(origins=origins,projects=projects,seed_sha256=sha(seed/"recordings.json"))
    write_json(root/"provenance/build.json",stats)
    (root/"provenance/boards.jsonl").write_text("".join(compact(v)+"\n" for v in groups.values()),encoding="utf8")
    meta=dict(language=["en"],tags=["kicad","tool-calling","multimodal","synthetic"],configs=[
        dict(config_name=name,default=name=="all",data_files=[dict(split=s,path=f"data/{pattern}/{s}-*.parquet")
             for s in SPLITS]) for name,pattern in [("all","*"),*((k,k) for k in SUBSETS)]])
    card=(HERE/"CARD.md").read_text("utf8")
    (root/"README.md").write_text("---\n"+yaml.safe_dump(meta,sort_keys=False)+"---\n"+card+
        "\n\n## Build counts\n\n"+f"{stats['examples']:,} conversations and {stats['images']:,} embedded images.\n\n"+
        "| Subset | Train | Validation | Test |\n|---|---:|---:|---:|\n"+
        "".join("| "+k+" | "+" | ".join(str(v[s]) for s in SPLITS)+" |\n" for k,v in stats["subsets"].items()),encoding="utf8")
    (root/".gitattributes").write_text("*.parquet filter=lfs diff=lfs merge=lfs -text\n",encoding="utf8")
    checksums(root)
    print("Finished",root,stats["examples"],dict(origins),flush=True)
    return root


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--projects",type=int,default=3750)
    parser.add_argument("--seed",type=Path,default=HERE/"seed")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    build(args.output or LOCAL/time.strftime("basics-%Y%m%d-%H%M%S"),args.projects,args.seed)
