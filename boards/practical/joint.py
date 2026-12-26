"""Extend a completed joint release without regenerating its boards, pairs or evidence."""
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil

import pyarrow.parquet as pq
from dataset_generator.package import SCHEMA, SPLITS, sha, write_json
from dataset_generator.kicad_with_oomp.release import PIN, PREF, headers
from dataset_generator.fundamentals.working import checksums

ORIGINAL="release-20261223-224734-486243"
ARCHIVE="retired-oomp-20261223"
TARGET="release-joint-v3"


def read(p):
    return json.loads(p.read_bytes())


def need(condition,reason):
    if not condition:
        raise ValueError(reason)


def manifest(root,digest):
    file=root/"SHA256SUMS"
    need(sha(file)==digest,"Wrong release manifest for "+root.name)
    result={}
    for line in file.read_text("utf8").splitlines():
        h,name=line.split("  ",1)
        rel=Path(name)
        need(not rel.anchor and ".." not in rel.parts and ":" not in name and
             name==rel.as_posix() and name not in result,"Invalid file manifest")
        result[name]=h
    return result


def verify_base(base,sample=False):
    receipt=read(base/"COMPLETE.json")
    need(receipt["input_sha256"]==PIN and receipt["build_mode"]==("sample" if sample else "release"),
         "Expected the original joint KiCad with OOMP edition")
    if not sample:
        need((receipt["conversations"],receipt["pairs"])==(458474,57794),
             "Expected the full 458,474 conversation / 57,794 preference release")
    for folder,field in [("sft","conversations"),("preferences","pairs")]:
        root=base/folder
        files=manifest(root,receipt["manifest_sha256"][folder])
        for item in ["provenance/build.json","provenance/parts.jsonl","kipilot/tools.json"]:
            need(sha(root/item)==files[item],"Source changed "+item)
        counts=read(root/"provenance/build.json")
        need(counts["examples"]==receipt[field] and "practical" not in counts["subsets"],"Wrong source counts")
    return receipt


def source(out):
    base=out/ORIGINAL
    if not base.exists():
        base=out.parent/ARCHIVE
    if not (base/"COMPLETE.json").is_file():
        raise FileNotFoundError(f"Reconnect E: and check {out/ORIGINAL} or {out.parent/ARCHIVE}. No pilot-only fallback.")
    return base,verify_base(base)


def component_splits(base):
    data=(base/"sft/provenance/parts.jsonl").read_text("utf8").splitlines()
    return {r["board_id"]:r["split"] for r in map(json.loads,data)}


def copy_checked(src,dest,digest):
    # This is also the resume path after an interruption while copying over SMB.
    dest.parent.mkdir(parents=True,exist_ok=True)
    if dest.is_file() and sha(dest)==digest:
        return
    temp=dest.with_name(dest.name+".partial")
    shutil.copyfile(src,temp)
    need(sha(temp)==digest,"Checksum failed for "+str(src))
    temp.replace(dest)


def merge(base,stage,out,status,*,sample=False):
    old=verify_base(base,sample)
    addition=read(stage/"COMPLETE.json")
    original=old["manifest_sha256"]
    dest=out/TARGET
    temp=out/("building-"+TARGET)
    need(not dest.exists(),"Combined release already exists")
    signature=dict(source=original,practical=addition["sha256"])
    guard=temp/"private/inputs.json"
    if temp.exists():
        need(guard.exists() and read(guard)==signature,"Existing partial build has different inputs")
    else:
        guard.parent.mkdir(parents=True,exist_ok=False)
        write_json(guard,signature)
    inherited=component_splits(base)
    examples=read(stage/"review/exercises.json")
    need(len(examples)==addition["exercises"] and examples,"Expected verified practical exercises")
    for rec in examples:
        case=rec["case"]
        if not sample:
            need(inherited.get(case["part"])==case["split"],"Component split conflict "+case["part"])
    sft=temp/"sft"
    # Keep preference data unchanged as a second training objective.
    for name in ["preferences","sft"]:
        root=base/name
        entries=manifest(root,original[name])
        for index,(file,digest) in enumerate(entries.items(),1):
            status[0]=f"Verifying and extending {name} {index}/{len(entries)}"
            copy_checked(root/file,temp/name/file,digest)
        copy_checked(root/"SHA256SUMS",temp/name/"SHA256SUMS",original[name])
    copy_checked(base/"private/evidence.sqlite",temp/"private/evidence.sqlite",old["evidence_sha256"])
    extra=stage/"sft"
    for file,digest in manifest(extra,addition["sha256"]).items():
        if file.startswith("data/practical/"):
            target=sft/file
        elif file=="example.png":
            target=sft/"preview/practical.png"
        else:
            target=sft/"provenance/practical"/file
        copy_checked(extra/file,target,digest)
    copy_checked(stage/"review/fixtures.zip",temp/"review/fixtures.zip",addition["review_sha256"])
    for name in ("exercises.json","rejected.json"):
        copy_checked(stage/"review"/name,temp/"review"/name,sha(stage/"review"/name))

    bank={}
    for tools in [sft/"kipilot/tools.json",sft/"provenance/practical/kipilot/tools.json"]:
        for tool in read(tools):
            key=tool["function"]["name"]
            need(bank.setdefault(key,tool)==tool,"Conflicting tool schema "+key)
    dispatch=read(sft/"kipilot/dispatch.json")
    for key in bank:
        server,tool=key.split("__",1)
        target=dict(server=server,tool=tool)
        need(dispatch.setdefault(key,target)==target,"Conflicting dispatch "+key)
    write_json(sft/"kipilot/tools.json",list(bank.values()))
    write_json(sft/"kipilot/dispatch.json",dispatch)
    meta=read(sft/"provenance/build.json")
    coverage=read(sft/"provenance/practical/coverage.json")
    need("practical" not in meta["subsets"] and coverage["examples"]==addition["rows"],"Wrong practical counts")
    meta["subsets"]["practical"]=coverage["subsets"]["practical"]
    meta["tasks"]=dict(Counter(meta["tasks"])+Counter(coverage["tasks"]))
    meta["images"]+=coverage["images"]
    meta["examples"]+=addition["rows"]
    meta["added"]+=addition["rows"]
    meta.update(format_version=3,tools=len(bank),joint_source=old["conversations"],
                practical_rows=addition["rows"],practical_exercises=len(examples),
                parent_manifests=original,practical_manifest=addition["sha256"])
    write_json(sft/"provenance/build.json",meta)
    for folder,stats,schema in [(sft,meta,SCHEMA),(temp/"preferences",read(temp/"preferences/provenance/build.json"),PREF)]:
        status[0]="Checking saved splits and counts in "+folder.name
        disk=Counter()
        new_ids=set()
        for file in (folder/"data").glob("*/*.parquet"):
            shard=pq.ParquetFile(file)
            need(shard.schema_arrow.equals(schema),"Unexpected schema "+file.name)
            subset=file.parent.name
            split=file.name.split("-")[0]
            disk[subset,split]+=shard.metadata.num_rows
            if subset=="practical":
                for row in shard.read(columns=["id","tool_names","split","subset"]).to_pylist():
                    need(row["split"]==split and row["subset"]==subset and row["id"] not in new_ids
                         and set(row["tool_names"])<=bank.keys(),"Invalid practical row")
                    new_ids.add(row["id"])
            shard.close()
        need(sum(disk.values())==stats["examples"] and all(disk[n,s]==counts.get(s,0)
             for n,counts in stats["subsets"].items() for s in SPLITS),"Release counts disagree")
    headers(sft,meta,False,sample)
    card=sft/"README.md"
    text=card.read_text("utf8").replace("## Three tool namespaces","## Four tool namespaces")
    text=text.replace("## Using the data",f"""## Practical extension

This edition retains all {old['conversations']:,} previous conversations once and adds
{addition['rows']:,} verified fragments from {len(examples):,} practical exercises.
The companion preferences dataset retains {old['pairs']:,} placement and routing pairs.
Use the default all configuration for the full supervised target. The practical configuration is
a view into the same rows. Do not concatenate both. For staged training, use the foundation,
then practical edits and repairs, then advanced project research, placement and routing.
Use preferences separately for ranking.

The practical exercises run on disposable KiCad projects. They cover inspection, contact fixtures,
lost replies, minimal repairs, PCB transfer and honest reporting when evidence is missing.
See the [coverage report](provenance/practical/coverage.json) and
[practical methodology](provenance/practical/README.md). The 4,096 token check applies to the
new rows only. Component splits follow the joint catalog. The practical geometry holdout applies
within this subset. Reference projects and support parts may contain familiar components.

## Using the data""")
    text=text.replace("- "+chr(96)+"oomp__","- "+chr(96)+"kct__"+chr(96)+" provides scoped part lookup, footprint assignment, PCB conversion and checks.\n- "+chr(96)+"oomp__")
    text=text.replace("The 6 new subsets","The 6 original OOMP subsets").replace(
        "No generated edit was executed.","Those layout proposals are simulated. The practical subset records actual scoped calls.").replace(
        "New proposals are previews.","Geometric layout proposals are previews.")
    card.write_text(text,encoding="utf8")
    with (sft/"LICENSE.md").open("a",encoding="utf8") as fp:
        fp.write("\n\nFor the practical extension see [OOMP attribution](provenance/practical/OOMP-LICENSE.md).\n")
    status[0]="Finalizing joint release checksums"
    checksums(sft)
    done=dict(old,format_version=3,conversations=meta["examples"],tools=len(bank),practical=addition,
              parent_manifests=original,completed=datetime.now(timezone.utc).isoformat(),
              manifest_sha256=dict(sft=sha(sft/"SHA256SUMS"),preferences=original["preferences"]))
    write_json(temp/"COMPLETE.json",done)
    temp.rename(dest)
    print(f"Joint release {dest} | {meta['examples']:,} conversations | {old['pairs']:,} preference pairs",flush=True)
    return dest
