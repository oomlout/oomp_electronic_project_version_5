"""One shared schema, split shards and task-specific Hugging Face configurations."""
from collections import Counter,defaultdict
from io import BytesIO
import hashlib
import json
import shutil

from datasets import Features, Value, List, Image as HFImage
from PIL import Image, ImageDraw, ImageOps
import pyarrow as pa
import pyarrow.parquet as pq
import yaml

from .protocol import HERE, SUBSETS, compact, validate
from .views import font

S = Value("string")
SCHEMA = Features(dict(id=S, board_id=S, family=S, split=S, subset=S, task=S,
    difficulty=Value("int8"), messages=List(dict(role=S,content=S,tool_call_id=S,
        tool_calls=List(dict(id=S,type=S,function=dict(name=S,arguments=S))))),
    tool_names=List(S), images=List(HFImage()), validation_json=S)).arrow_schema
SPLITS=("train","validation","test")


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def write_json(path,data):
    path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n",encoding="utf8")


class Shards:
    def __init__(self,root,validator=validate,subsets=SUBSETS):
        self.root=root
        self.validator=validator
        self.subsets=subsets
        self.buffers=defaultdict(list)
        self.sizes=Counter()
        self.index=Counter()
        self.counts=Counter()
        self.tasks=Counter()
        self.sample={}
        self.ids=set()
        self.images=0

    def add(self,r):
        self.validator(r)
        if r["id"] in self.ids:
            raise ValueError("Duplicate example "+r["id"])
        self.ids.add(r["id"])
        key=(r["subset"],r["split"])
        self.counts[key]+=1
        self.tasks[r["task"]]+=1
        self.images+=len(r["images"])
        if r["images"] and r["split"]=="train":
            self.sample.setdefault(r["task"],r)
        self.buffers[key].append(r)
        self.sizes[key]+=sum(len(x["bytes"]) for x in r["images"])+len(compact(r["messages"]))
        if self.sizes[key]>=16_000_000 or len(self.buffers[key])>=768:
            self.flush(key)

    def flush(self,key):
        rows=self.buffers.pop(key,[])
        if not rows:
            return
        name,split=key
        path=self.root/"data"/name/f"{split}-{self.index[key]:05d}.parquet"
        path.parent.mkdir(parents=True,exist_ok=True)
        table=pa.Table.from_pylist(rows,schema=SCHEMA)
        pq.write_table(table,path,compression="zstd",row_group_size=64,use_dictionary=["board_id","task","family"])
        self.sizes[key]=0
        self.index[key]+=1

    def finish(self):
        for key in sorted(self.buffers):
            self.flush(key)
        subsets={name:{split:self.counts[name,split] for split in SPLITS}
                 for name in self.subsets if any(self.counts[name,s] for s in SPLITS)}
        return dict(examples=len(self.ids),images=self.images,subsets=subsets,tasks=dict(sorted(self.tasks.items())))


def preview(root,sample,stats):
    out=root/"preview"
    out.mkdir()
    chosen=next((x for name in ["route_gap","route_bend","resolve_net"]
                 if (x:=sample.get(name)) and len(x["images"])==2),None)
    if chosen:
        for key,im in zip(["schematic","copper"],chosen["images"]):
            (out/f"{key}.png").write_bytes(im["bytes"])
    im=Image.new("RGB",(1440,850),"#0a2031")
    d=ImageDraw.Draw(im)
    d.text((52,34),"OOMP    /    KiCad design exercises",fill="#f0f6ff",font=font(48,True))
    d.text((55,106),f"{stats['boards']:,} source pairs     /     {stats['examples']:,} conversations     /     {stats['images']:,} image inputs",
           fill="#65dfbf",font=font(26))
    if chosen:
        for i,(label,pic) in enumerate(zip(["Schematic detail","Board geometry"],chosen["images"])):
            x=54+681*i
            d.text((x,179),label,fill="#bcd7e4",font=font(22,True))
            art=ImageOps.pad(Image.open(BytesIO(pic["bytes"])).convert("RGB"),(650,420),color="white" if i==0 else "#0c2032")
            im.paste(art,(x,219))
        d.text((54,677),chosen["task"].replace("_"," ").title(),font=font(28,True),fill="white")
        d.text((54,728),"KiPilot tool targets     /     Training example "+chosen["id"],font=font(23),fill="#65dfbf")
    else:
        for i,(name,splits) in enumerate(stats["subsets"].items()):
            d.text((54,200+i*74),f"{name}    {sum(splits.values()):,}",fill="white",font=font(28))
    im.save(out/"overview.png")
    chart=Image.new("RGB",(1440,684),"#f3f6f8")
    d=ImageDraw.Draw(chart)
    d.text((50,34),"Training, validation and test examples by subset",font=font(36,True),fill="#102c3c")
    maximum=max(sum(x.values()) for x in stats["subsets"].values())
    for i,(name,splits) in enumerate(stats["subsets"].items()):
        y=110+i*70
        title=name.replace("_"," ").capitalize().replace("Pcb","PCB").replace("pcb","PCB").replace("Kipilot","KiPilot")
        d.text((50,y),title,font=font(25),fill="#102c3c")
        left=467
        for split,col in zip(SPLITS,["#165a72","#20ad95","#f5a348"]):
            w=800*splits[split]/maximum
            if w:
                d.rectangle((left,y,left+w,y+30),fill=col)
            left+=w
        d.text((1375,y),f"{sum(splits.values()):,}",anchor="ra",font=font(23,True),fill="#102c3c")
    for i,(s,col) in enumerate(zip(SPLITS,["#165a72","#20ad95","#f5a348"])):
        d.rectangle((466+250*i,614,491+250*i,639),fill=col)
        d.text((504+250*i,610),s,font=font(24),fill="#102c3c")
    chart.save(out/"distribution.png")
    return chosen and chosen["id"]


def publish_files(root,stats,sample,metadata,excluded):
    for path in ["kipilot/tools.json","kipilot/LICENSE.txt","loader.py","requirements.txt"]:
        (root/path).parent.mkdir(exist_ok=True)
        shutil.copyfile(HERE/path,root/path)
    (root/"provenance").mkdir()
    for file,rows in [("boards",metadata),("excluded",excluded)]:
        (root/f"provenance/{file}.jsonl").write_text("".join(compact(x)+"\n" for x in rows),encoding="utf8")
    stats["preview_id"]=preview(root,sample,stats)
    write_json(root/"provenance/build.json",stats)
    configs=[]
    for name in ["all",*stats["subsets"]]:
        paths=[]
        for split in SPLITS:
            if any(s[split] for k,s in stats["subsets"].items() if name in (k,"all")):
                folder="*" if name=="all" else name
                paths.append(dict(split=split,path=f"data/{folder}/{split}-*.parquet"))
        config=dict(config_name=name,data_files=paths)
        if name=="all":
            config["default"]=True
        configs.append(config)
    header=dict(language=["en"],license="other",license_name="mixed-upstream-rights-review-required",
                license_link="README.md#rights",tags=["kicad","electronics","tool-calling","multimodal"],
                configs=configs)
    body=(HERE/"CARD.md").read_text(encoding="utf8")
    counts="\n".join(f"| {name} | {s['train']:,} | {s['validation']:,} | {s['test']:,} |"
                     for name,s in stats["subsets"].items())
    body=body.replace("{{counts}}",counts).replace("{{examples}}",f"{stats['examples']:,}").replace("{{boards}}",str(stats["boards"]))
    (root/"README.md").write_text("---\n"+yaml.safe_dump(header,sort_keys=False)+"---\n\n"+body,encoding="utf8")
    (root/".gitattributes").write_text("*.parquet filter=lfs diff=lfs merge=lfs -text\n",encoding="utf8")
    paths=sorted(p for p in root.rglob("*") if p.is_file())
    (root/"SHA256SUMS").write_text("".join(f"{sha(p)}  {p.relative_to(root).as_posix()}\n" for p in paths),encoding="utf8")
