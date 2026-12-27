"""Two independently loadable Hugging Face datasets with shared, namespaced tools."""
from collections import Counter,defaultdict
import json
from pathlib import Path
import shutil

import pyarrow as pa
import pyarrow.parquet as pq
import yaml
from datasets import Features

from dataset_generator.package import SCHEMA,Shards,SPLITS,sha,write_json
from dataset_generator.protocol import SUBSETS,compact
from dataset_generator.fundamentals.working import SUBSETS as BASIC,checksums
from .dialogue import check,legacy,EXTRA
from .layout import score

HERE=Path(__file__).parent
PIN="801df2b802a427244dcce75c1ce2447d0c1107e2bbcef09276916d94e7287f18"
ALL=(*BASIC,*SUBSETS,*EXTRA)
F=Features.from_arrow_schema(SCHEMA)
PREF=Features({**{k:F[k] for k in ("id","board_id","family","split","task","tool_names","images","validation_json")},
    **{k:F["messages"] for k in ("prompt","chosen","rejected")},"reason":F["task"]}).arrow_schema


def manifest(base):
    if sha(base/"SHA256SUMS")!=PIN:
        raise ValueError("Expected the verified 206,078-row KiCad Curriculum edition 801df2b8")
    return {n:h for h,n in (line.split("  ",1) for line in (base/"SHA256SUMS").read_text("utf8").splitlines())}


def checked(base,files,name):
    path=base/name
    if sha(path)!=files[name]:
        raise ValueError("Wrong source digest: "+name)
    return path


def validate_pair(pair,validators):
    record=json.loads(pair["validation_json"])
    good=record["selected"]
    vals=[score(x,record["rule"]) for x in record["choices"]]
    if vals[good][0] or vals[good]>=vals[1-good]:
        raise ValueError("Invalid ranking")
    for field,i in (("chosen",good),("rejected",1-good)):
        fn=pair[field][0]["tool_calls"][0]["function"]
        args=json.loads(fn["arguments"])
        validators[fn["name"]].validate(args)
        if args.get("dry_run") is not True:
            raise ValueError("Unsafe candidate")
        def pos(p):
            return [p["x_mm"],p["y_mm"]]
        geom=list(map(pos,args["points"])) if "points" in args else pos(args)
        if geom!=record["choices"][i]:
            raise ValueError("Preference geometry mismatch")


def headers(root,stats,preference,sample):
    name="preferences" if preference else "sft"
    configs=[]
    for subset in ["all",*stats["subsets"]]:
        paths=[]
        for split in SPLITS:
            if not any(counts.get(split,0) for n,counts in stats["subsets"].items() if subset in ("all",n)):
                continue
            paths.append(dict(split=split,path=f"data/{'*' if subset=='all' else subset}/{split}-*.parquet"))
        config=dict(config_name=subset,data_files=paths)
        if subset=="all":
            config["default"]=True
        configs.append(config)
    header=dict(pretty_name="KiCad with OOMP"+(" • Geometric preferences" if preference else ""),
        language=["en"],license="other",license_name="source-specific",license_link="LICENSE.md",
        tags=["electronics","kicad","mcp","tool-calling","multimodal","synthetic",
              "preference-data" if preference else "instruction-tuning"],configs=configs)
    table=["| Configuration | Train | Validation | Test | Total |","|---|---:|---:|---:|---:|"]
    for n,counts in stats["subsets"].items():
        table.append("| "+n+" | "+" | ".join(f"{counts.get(s,0):,}" for s in SPLITS)+f" | {sum(counts.values()):,} |")
    body=(HERE/(name+".md")).read_text("utf8")
    intro=("**Small validation build. Counts do not represent the full release.**\n\n" if sample else "")
    body=intro+body.replace("{{count}}",f"{stats['examples']:,}").replace("{{counts}}","\n".join(table))
    gallery="\n".join(f"![{img.stem.replace('_',' ').title()} exercise](preview/{img.name})"
                      for img in sorted((root/"preview").glob("*.png")))
    (root/"README.md").write_text("---\n"+yaml.safe_dump(header,sort_keys=False)+"---\n"+body+"\n"+gallery+"\n",encoding="utf8")
    (root/".gitattributes").write_text("*.parquet filter=lfs diff=lfs merge=lfs -text\n",encoding="ascii")


class Publication:
    def __init__(self,out,base,bank,validators,sample):
        self.base=base
        self.files=manifest(base)
        self.targets=[out/"sft",out/"preferences"]
        self.validators=validators
        self.sample=sample
        self.shards=Shards(self.targets[0],lambda r:check(r,validators),ALL)
        self.counts=defaultdict(Counter)
        self.pairs=defaultdict(list)
        self.indices=Counter()
        self.tasks=Counter()
        self.groups={}
        self.prompts=set()
        self.duplicate=0
        self.pictures=set()
        self.pair_images=0
        self.inherited=0
        self.bank=bank
        for root in self.targets:
            for folder in ("kipilot","provenance","preview"):
                (root/folder).mkdir(parents=True,exist_ok=True)
            write_json(root/"kipilot/tools.json",list(bank.values()))
            write_json(root/"kipilot/dispatch.json",{name:dict(server=name.split("__")[0],tool=name.split("__")[1]) for name in bank})
            shutil.copyfile(checked(base,self.files,"kipilot/LICENSE.txt"),root/"kipilot/LICENSE.txt")
            for name in ("provenance/boards.jsonl","provenance/sources.csv","provenance/practice.jsonl"):
                shutil.copyfile(checked(base,self.files,name),root/name)
            license_text=checked(base,self.files,"LICENSE.md").read_text("utf8")
            (root/"LICENSE.md").write_text((HERE/"RIGHTS.md").read_text("utf8")+"\n\n"+license_text.replace(
                "(SOURCES.md)","(README.md)").replace("(preview/overview.png)","(README.md)"),encoding="utf8")
        shutil.copyfile(checked(base,self.files,"examples/loader.py"),self.targets[0]/"loader.py")

    def keep_base(self):
        """Stream and namespace the original rows, preserving their targets and split assignments."""
        entries=sorted(n for n in self.files if n.startswith("data/") and n.endswith(".parquet"))
        seen=set()
        for i,name in enumerate(entries):
            sub=Path(name).parent.name
            split=Path(name).name.split("-")[0]
            if self.sample and (sub,split) in seen:
                continue
            seen.add((sub,split))
            source=checked(self.base,self.files,name)
            dest=self.targets[0]/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            with pq.ParquetWriter(dest,SCHEMA,compression="zstd",use_dictionary=["task","board_id","family"]) as writer:
                for batch in pq.ParquetFile(source).iter_batches(batch_size=4 if self.sample else 128):
                    rows=[legacy(r) for r in batch.to_pylist()]
                    if any(set(r["tool_names"])-self.bank.keys() or r["split"]!=split or r["subset"]!=sub for r in rows):
                        raise ValueError(name)
                    for r in rows:
                        self.shards.tasks[r["task"]]+=1
                        self.shards.images+=len(r["images"])
                    self.shards.counts[(sub,split)]+=len(rows)
                    self.inherited+=len(rows)
                    writer.write_table(pa.Table.from_pylist(rows,schema=SCHEMA),row_group_size=64)
                    if self.sample:
                        break
            if (i+1)%20==0:
                print(f"Original KiCad data | {i+1}/{len(entries)} shards | {self.inherited:,} examples",flush=True)
        if not self.sample and self.inherited!=206078:
            raise ValueError("Incomplete base release")

    def add(self,row,pair=None):
        split=row["split"]
        if self.groups.setdefault(row["family"],split)!=split:
            raise ValueError("Split crossed by "+row["family"])
        from hashlib import sha256
        prompt=sha256(row["messages"][1]["content"].encode()).digest()
        if prompt in self.prompts:
            self.duplicate+=1
            return
        self.prompts.add(prompt)
        self.shards.add(row)
        sub=row["subset"]
        if row["images"] and sub not in self.pictures and split=="train":
            for root in self.targets if pair else self.targets[:1]:
                (root/"preview"/(sub+".png")).write_bytes(row["images"][0]["bytes"])
            self.pictures.add(sub)
        if pair:
            validate_pair(pair,self.validators)
            if pair["chosen"]!=[row["messages"][-1]] or pair["prompt"]!=row["messages"][:-1]:
                raise ValueError("SFT and comparison differ")
            k=(sub,split)
            self.counts[sub][split]+=1
            self.tasks[pair["task"]]+=1
            self.pair_images+=len(pair["images"])
            self.pairs[k].append(pair)
            if len(self.pairs[k])>=512:
                self.flush(k)

    def flush(self,k):
        rows=self.pairs.pop(k)
        sub,split=k
        dest=self.targets[1]/"data"/sub/f"{split}-{self.indices[k]:05}.parquet"
        dest.parent.mkdir(parents=True,exist_ok=True)
        pq.write_table(pa.Table.from_pylist(rows,schema=PREF),dest,compression="zstd",row_group_size=64)
        self.indices[k]+=1

    def finish(self,receipt,components):
        stats=self.shards.finish()
        stats.update(inherited=self.inherited,added=stats["examples"],examples=stats["examples"]+self.inherited,
                     duplicate_prompts_skipped=self.duplicate)
        for k in list(self.pairs):
            self.flush(k)
        pref=dict(examples=sum(self.tasks.values()),tasks=dict(self.tasks),images=self.pair_images,
                  subsets={s:{sp:c[sp] for sp in SPLITS} for s,c in sorted(self.counts.items())})
        if set(EXTRA)-set(stats["subsets"]) or set(pref["subsets"])!={"placement","routing"}:
            raise ValueError("Insufficient evidence to cover the requested tasks")
        for i,(root,counts) in enumerate(zip(self.targets,(stats,pref))):
            disk=Counter()
            for path in (root/"data").glob("*/*.parquet"):
                disk[path.parent.name,path.name.split("-")[0]]+=pq.ParquetFile(path).metadata.num_rows
            if sum(disk.values())!=counts["examples"] or any(
                disk[n,s]!=c[s] for n,c in counts["subsets"].items() for s in SPLITS):
                raise ValueError("Saved shard counts disagree")
            write_json(root/"provenance/build.json",dict(**counts,**receipt))
            with (root/"provenance/parts.jsonl").open("w",encoding="utf8") as f:
                for item in components:
                    f.write(compact(item)+"\n")
            headers(root,counts,bool(i),self.sample)
            checksums(root)
            print(f"{root.name}: {counts['examples']:,} examples, {counts['images']:,} embedded images",flush=True)
        return stats,pref
