"""Prepare a new, local-only training bundle. Never register or start a run."""
import argparse
import json
from pathlib import Path
import shutil
import time

from boards.training.data import digest,files,read,save,workload
from boards.training.index import catalog
from dataset_generator.fundamentals.working import LOCAL,build,checksums,HERE

DESIGN=LOCAL.parent/"huggingface/oomp-kicad-design"


def combine(original,practice,out):
    out.mkdir(parents=True,exist_ok=False)
    (out/"provenance").mkdir()
    (out/"kipilot").mkdir()
    groups=[]
    count=0
    definitions={}
    sources={}
    for kind,src in [("design",original),("practice",practice)]:
        sources[kind]=digest(src/"SHA256SUMS")
        entries=dict(files(src))
        for n in ("provenance/build.json","provenance/boards.jsonl","kipilot/tools.json"):
            if n not in entries:
                raise ValueError("Missing "+n)
        for i,(name,sha) in enumerate(entries.items()):
            path=src/name
            if digest(path)!=sha:
                raise ValueError("Checksum mismatch "+name)
            if name.startswith("data/") and name.endswith(".parquet"):
                dst=out/name
                if dst.exists():
                    raise ValueError("Duplicate shard")
                dst.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(path,dst)
                if digest(dst)!=sha:
                    raise ValueError("Copy mismatch "+name)
            if i%25==0:
                print(kind,i,"of",len(entries),"files checked",flush=True)
        for t in read(src/"kipilot/tools.json"):
            key=t["function"]["name"]
            if definitions.setdefault(key,t)!=t:
                raise ValueError("Conflicting tool "+key)
        groups.extend((src/"provenance/boards.jsonl").read_text("utf8").splitlines())
        count+=read(src/"provenance/build.json")["examples"]
    if len({json.loads(g)["board_id"] for g in groups})!=len(groups):
        raise ValueError("Duplicate board or scenario")
    (out/"provenance/boards.jsonl").write_text("\n".join(groups)+"\n",encoding="utf8")
    save(out/"provenance/build.json",dict(examples=count,sources=sources))
    save(out/"kipilot/tools.json",list(definitions.values()))
    shutil.copyfile(practice/"kipilot/LICENSE.txt",out/"kipilot/LICENSE.txt")
    (out/"README.md").write_text("# Private training input\n\nKeep both source releases for documentation and attribution. Do not publish this merged training cache.\n",encoding="utf8")
    checksums(out)


def prepare(original,practice,folder):
    folder.mkdir(parents=True,exist_ok=False)
    release=folder/"training-input"
    combine(original,practice,release)
    setup=folder/"setup"
    setup.mkdir()
    package,counts=catalog(release)
    if len(json.dumps(package,ensure_ascii=False,separators=(",",":")).encode())>8388608:
        raise ValueError("Catalog too large")
    save(setup/"catalog.json",package)
    save(setup/"counts.json",counts)
    phases={}
    for phase in ("foundation","coarse","refiner"):
        design,practice_rows=workload(counts["train"],phase)
        phases[phase]=dict(design=design,practice=practice_rows,total=design+practice_rows)
        print(phase,phases[phase],flush=True)
    save(setup/"curriculum.json",phases)
    print("Local bundle ready.",folder,"No runs registered.",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--design",type=Path,default=DESIGN)
    parser.add_argument("--practice",type=Path)
    parser.add_argument("--seed",type=Path,default=HERE/"seed")
    parser.add_argument("--projects",type=int,default=3750)
    parser.add_argument("--basics-only",action="store_true",help="Skip the merged training input")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    if args.basics_only:
        if args.practice:
            parser.error("--practice supplies an existing release and cannot be used with --basics-only")
        build(args.output or LOCAL/time.strftime("basics-%Y%m%d-%H%M%S"),args.projects,args.seed)
        raise SystemExit(0)
    if not (args.design/"SHA256SUMS").is_file():
        parser.error("Supply --design with the original verified release directory")
    dest=args.output or LOCAL/time.strftime("course-%Y%m%d-%H%M%S")
    practice=args.practice or build(dest.with_name(dest.name+"-basics"),args.projects,args.seed)
    prepare(args.design,practice,dest)
