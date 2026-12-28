"""Build CPU-only next-action data. No training, inference, probes or live CAD writes."""
import os
os.environ.update(CUDA_VISIBLE_DEVICES="-1",HIP_VISIBLE_DEVICES="-1",ROCR_VISIBLE_DEVICES="-1",HF_HUB_OFFLINE="1")
from pathlib import Path
import argparse,base64,shutil,zipfile,json
from collections import Counter,defaultdict
from random import Random
import yaml
from dataset_generator.package import Shards,SPLITS
from dataset_generator.fundamentals.working import checksums
from .sources import ROOT,WORK,LIB,PARENT,OUT,MANIFEST,PIN,read,write,sha
from .decisions import sample,tools,compact,compact_tool,Draft202012Validator

def location(phase):
    return OUT/("decision-v4-"+phase)

def copy_collection(name,out):
    src=PARENT/name
    receipt=read(PARENT/"COMPLETE.json")
    if sha(src/"SHA256SUMS")!=receipt["manifest_sha256"][name]:
        raise ValueError("The original source manifest changed")
    items=(src/"SHA256SUMS").read_text("utf8").splitlines()
    for i,line in enumerate(items,1):
        h,file=line.split("  ",1)
        p=Path(file)
        if p.anchor or ".." in p.parts or ":" in file:
            raise ValueError("Invalid manifest path")
        if name=="sft" and file in ("README.md","kipilot/tools.json","kipilot/dispatch.json","provenance/build.json"):
            continue
        dest=out/p
        dest.parent.mkdir(exist_ok=True,parents=True)
        if not dest.is_file() or sha(dest)!=h:
            tmp=dest.with_suffix(".copying")
            shutil.copyfile(src/p,tmp)
            if sha(tmp)!=h:
                raise IOError("Transfer interrupted "+file)
            tmp.replace(dest)
        if i%50==0:
            print(name,"retained",i,"/",len(items),flush=True)
    if name=="preferences":
        shutil.copyfile(src/"SHA256SUMS",out/"SHA256SUMS")

def card(root,phase,stats,details):
    configs=[]
    for subset in ["all",*stats["subsets"]]:
        configs.append(dict(config_name=subset,default=True if subset=="all" else False,data_files=[
            dict(split=s,path=f"data/{'*' if subset=='all' else subset}/{s}-*.parquet") for s in SPLITS
            if subset=="all" or stats["subsets"][subset][s]]))
    header=dict(language=["en"],license="other",license_name="source-specific",license_link="LICENSE.md",
                tags=["kicad","electronics","tool-calling","multimodal"],configs=configs)
    intro=("A balanced next-decision pilot. The replay subset samples compatible earlier KiCad tasks."
           if phase=="pilot" else "This edition includes all 458,474 joint source conversations once. The original 57,794 layout preference pairs are separate. Use the all configuration once. The subset views overlap it.")
    table="\n".join(f"| {k} | {v['train']:,} | {v['validation']:,} | {v['test']:,} |" for k,v in stats["subsets"].items())
    body=f"""# KiCad with OOMP · decision training v4 · {phase}

{intro} There are {stats['examples']:,} conversations before runtime length filtering.

| Subset | Train | Validation | Test |
|---|---:|---:|---:|
{table}

## Evidence and limits

The decision subset uses the installed OOMP catalog, real symbol-local pin geometry, hand or machine footprints and KiCad XML exports of isolated, unpowered contact networks. The generator compared exact reference and pin groups against the intended wiring and retained {details['exercises']} distinct source exercises across all splits. It excluded {details['excluded']} source candidates. The images in new gap tasks are synthetic local views. A deliberately absent pin, a lost reply and a blocked transfer are hypothetical states. New tool calls are targets, never reports of executed operations. No electrical rating, board transfer, ERC, DRC or manufacturing approval is implied.

![Example contact detail](preview/contact.png)

The stable part IDs follow the previous catalog split. Within the new contact exercises each machine pad layout belongs to one split. Support resistors and older projects can contain familiar parts. Parameterized templates can repeat. All decisions from a contact exercise remain together. Review the provenance files for source hashes and counts. Preserve the private source archive separately.

## Training use

Resolve the ordered row menu from kipilot/tools.json. Dispatch maps scoped kct and kipilot names back to servers. Use the short versions in kipilot/scoped.json for decisions and replay. Treat messages as data. Decode function arguments once. Attach images in order. Never include validation_json, IDs, source dispositions or expected answers as user input. Only the final assistant action or reply is supervised in decisions and replay. Prior joint conversations remain intact as broad research and design practice, with their original assistant spans. Do not present a research-only call as available in a scoped editor. Keep test for a later independent evaluation.
"""
    (root/"README.md").write_text("---\n"+yaml.safe_dump(header,sort_keys=False)+"---\n\n"+body,encoding="utf8")

def example(r,picture=False):
    m=r["messages"]
    last=m[-1]
    media=[]
    if picture and r["images"]:
        import hashlib
        b=r["images"][0]["bytes"]
        media=[dict(base64=base64.b64encode(b).decode(),sha256=hashlib.sha256(b).hexdigest())]
    return dict(id=r["id"],title=r["task"].replace("_"," ")+" · "+r["board_id"][:60],
                source="OOMP / KiCad",split=r["split"],phase=r["subset"],label=r["task"],
                system=m[0]["content"],prompt=m[1]["content"],
                text=last["content"] or compact(last["tool_calls"][0]["function"]),
                metadata=dict(group_id=r["family"],exercise=r["board_id"]),media=media)

def build(phase):
    pilot=phase=="pilot"
    out=location(phase)
    root=out/"training-input"
    if (out/"COMPLETE.json").exists():
        print("Already packaged",out)
        return
    for sub in ("preview","provenance","kipilot"):
        (root/sub).mkdir(exist_ok=True,parents=True)
    if sha(PARENT/"sft/SHA256SUMS")!=PIN:
        raise ValueError("Wrong original joint edition")
    inputs=read(WORK/(phase+"_contacts.json"))
    bank=tools()
    additions=sample(inputs,pilot,bank)
    if not pilot:
        copy_collection("sft",root)
        copy_collection("preferences",out/"preferences")
    else:
        for f in ["kipilot/LICENSE.txt","loader.py","LICENSE.md",".gitattributes"]:
            shutil.copyfile(PARENT/"sft"/f,root/f)
    used=set()
    procedures=Counter()
    bysplit=defaultdict(Counter)
    train_exercises=set()
    menu=set()
    examples=[]
    seen=Counter()
    pictures=set()
    # Schema enforcement is part of construction, with no call dispatch.
    schemas={k:Draft202012Validator(t["function"]["parameters"]) for k,t in bank.items()}
    def assemble(r):
        if r["messages"][-1]["role"]!="assistant":
            raise ValueError("Incomplete label")
        for m in r["messages"]:
            for call in m.get("tool_calls") or []:
                fn=call["function"]
                if fn["name"] not in r["tool_names"]:
                    raise ValueError("Tool absent from menu")
                schemas[fn["name"]].validate(json.loads(fn["arguments"]))
    writer=Shards(root,validator=assemble,subsets=("decisions","replay"))
    for row in additions:
        writer.add(row)
        record=json.loads(row["validation_json"])
        bysplit[row["split"]][record["bucket"]]+=1
        menu.update(row["tool_names"])
        if row["subset"]=="decisions":
            used.add(record["exercise"])
            if row["split"]=="train":
                train_exercises.add(record["exercise"])
                procedures[record["category"]]+=1
        key=(row["split"],row["task"])
        if seen[key]<2 and row["split"]!="test":
            pic=bool(row["images"] and row["task"] not in pictures and len(pictures)<4)
            examples.append(example(row,pic))
            seen[key]+=1
            if pic:
                pictures.add(row["task"])
        if row["task"]=="d4_gap" and row["split"]=="train" and not (root/"preview/contact.png").exists():
            (root/"preview/contact.png").write_bytes(row["images"][0]["bytes"])
    extension=writer.finish()
    if len(train_exercises)<256:
        raise ValueError("Insufficient grounded training exercises")
    cases=[r for r in inputs["accepted"] if "v4-"+r["id"] in used]
    sourcekeys=sorted({c["source"] for c in cases})
    with zipfile.ZipFile(out/"private-sources.zip","w",compression=zipfile.ZIP_DEFLATED) as z:
        for key in sourcekeys:
            for f in ("source.json","contacts.kicad_sch","contacts.xml"):
                z.write(WORK/"contacts"/key/f,key+"/"+f)
        z.writestr("excluded.json",compact(inputs["excluded"]))
    details=dict(exercises=len(used),train_exercises=len(train_exercises),
        train_distinct_primary_ids=len({c["part"] for c in cases if c["split"]=="train"}),
        train_distinct_layouts=len({c["layout"] for c in cases if c["split"]=="train"}),
        decisions_by_split=bysplit,train_categories=procedures,excluded=len(inputs["excluded"]),
        manifest=MANIFEST,parent_sft_sha256=PIN,source_zip=sha(out/"private-sources.zip"))
    stats=extension.copy()
    if not pilot:
        parent=read(PARENT/"sft/provenance/build.json")
        stats.update(examples=parent["examples"]+extension["examples"],images=parent["images"]+extension["images"],
            subsets={**parent["subsets"],**extension["subsets"]},tasks=dict(Counter(parent["tasks"])+Counter(extension["tasks"])))
        import pyarrow.parquet as pq
        for name in parent["subsets"]:
            file=next((root/"data"/name).glob("train-*.parquet"))
            with pq.ParquetFile(file) as pf:
                row=next(pf.iter_batches(batch_size=1)).to_pylist()[0]
                examples.append(example(row,False))
        write(root/"provenance/parent.json",parent)
    else:
        bank={n:t for n,t in bank.items() if n in menu}
    stats.update(version=4,decisions=details,tools=len(bank),phase=phase)
    write(root/"kipilot/tools.json",list(bank.values()))
    write(root/"kipilot/scoped.json",[compact_tool(bank[n]) for n in sorted(menu)])
    write(root/"kipilot/dispatch.json",{n:dict(server=n.split("__")[0],tool=n.split("__")[1]) for n in bank})
    write(root/"provenance/build.json",stats)
    write(root/"provenance/decision-sources.json",[
        {k:r[k] for k in ("id","source","source_sha","part","layout","split","variant","symbol_sha","pad_sha")} for r in cases])
    shutil.copyfile(LIB/"LICENSE.md",root/"provenance/OOMP-LICENSE.md")
    with (root/"LICENSE.md").open("a",encoding="utf8") as fp:
        fp.write("\nThe decision extension uses OOMP library assets. See [attribution](provenance/OOMP-LICENSE.md).\n")
    card(root,phase,stats,details)
    checksums(root)
    h=sha(root/"SHA256SUMS")
    counts={s:sum(v[s] for v in stats["subsets"].values()) for s in SPLITS}
    write(WORK/(phase+"_examples.json"),examples)
    write(out/"COMPLETE.json",dict(phase=phase,release_sha256=h,counts=counts,**details,
        separate_preferences=0 if pilot else read(PARENT/"COMPLETE.json")["pairs"]))
    print("Packaged",phase,h,counts,flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("phase",choices=["pilot","full"])
    build(ap.parse_args().phase)
