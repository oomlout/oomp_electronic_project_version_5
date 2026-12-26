"""Check the actual training template and publish only complete exercises."""
from collections import Counter,defaultdict
from contextlib import contextmanager
import base64, json, os, subprocess, shutil
from pathlib import Path
import yaml
import pyarrow.parquet as pq
from dataset_generator.package import Shards,SCHEMA,write_json,sha
from dataset_generator.fundamentals.working import checksums
from .lab import LOCAL,ROOT,HIDDEN,require,compact,safe
from .plan import SPLITS,QUOTAS,SUPPORT,LIB


@contextmanager
def counter():
    exe=LOCAL/"kicad-trainer-test/Scripts/python.exe"
    with subprocess.Popen([exe,"-B","-X","utf8","-u","-m","boards.practical.tokens"],cwd=ROOT,
            stdin=subprocess.PIPE,stdout=subprocess.PIPE,creationflags=HIDDEN,
            env=dict(os.environ,HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1")) as proc:
        try:
            if proc.stdout.readline().strip()!=b"READY":
                raise RuntimeError("Local Qwen processor unavailable")
            def measure(tools,rows):
                entries=[dict(r,images=[base64.b64encode(im["bytes"]).decode() for im in r["images"]]) for r in rows]
                menu={k:tools[k] for r in rows for k in r["tool_names"]}
                proc.stdin.write((compact([menu,entries])+"\n").encode())
                proc.stdin.flush()
                line=proc.stdout.readline()
                if not line:
                    raise RuntimeError("Token counter stopped")
                counts=json.loads(line)
                for row,n in zip(rows,counts,strict=True):
                    require(0<n<=4096,f"Token limit {row['task']} {n}")
                return counts
            yield measure
        finally:
            proc.stdin.close()


def validate(row):
    safe(row["messages"])
    require(row["messages"][-1]["role"]=="assistant","Missing reply")
    pending=None
    for m in row["messages"]:
        if pending:
            require(m["role"]=="tool" and m["tool_call_id"]==pending,"Tool response mismatch")
            pending=None
        elif m.get("tool_calls"):
            call,=m["tool_calls"]
            require(call["function"]["name"] in row["tool_names"] and
                    isinstance(json.loads(call["function"]["arguments"]),dict),"Bad arguments")
            pending=call["id"]
        else:
            require(m["role"]!="tool","Orphan tool result")
    require(not pending,"Unanswered call")


def checkpoint(lab,proof,out,measure):
    import pyarrow as pa
    for row in lab.rows:
        validate(row)
    lengths=measure(lab.bank,lab.rows)
    local={k:lab.bank[k] for row in lab.rows for k in row["tool_names"]}
    safe([proof,lab.calls,local])
    write_json(out/"calls.json",lab.calls)
    write_json(out/"tools.json",local)
    pq.write_table(pa.Table.from_pylist(lab.rows,schema=SCHEMA),out/"rows.parquet",compression="zstd")
    receipt=dict(case=lab.case,proof=proof,lengths=lengths,version=lab.version,
        schema_sha256=sha(out/"tools.json"),transcript=sha(out/"calls.json"),rows=sha(out/"rows.parquet"))
    write_json(out/"receipt.tmp",receipt)
    (out/"receipt.tmp").replace(out/"receipt.json")


def report(records):
    result={}
    for split in SPLITS:
        selected=[r for r in records if r["case"]["split"]==split]
        cases=[r["case"] for r in selected]
        verified=[r["case"] for r in selected if "observed" in r["proof"]]
        result[split]=dict(exercises=len(cases),saved=len(verified),
            distinct_saved_ids=len({c["part"] for c in verified}),
            distinct_saved_layouts=len({c["layout"] for c in verified}),
            transfers=sum(c["transfer"] for c in verified),
            lost_reply=sum(c["goal"].startswith("lost") for c in verified),
            supporting_parts=Counter(k for r in selected for k in r["proof"].get("supporting",[])),
            **{k:dict(Counter(c[k] for c in cases)) for k in
                ("group","layout","pins","goal","variant","family","part")})
    return result


def publish(folders,release,rejections,metadata):
    public=release/"sft"
    public.mkdir(exist_ok=True,parents=True)
    (public/"kipilot").mkdir(exist_ok=True)
    review=release/"review"
    review.mkdir(exist_ok=True)
    writer=Shards(public,validator=validate,subsets=("practical",))
    records=[]
    actions=defaultdict(Counter)
    bank={}
    owners={}
    sample=None
    for folder in folders:
        rec=json.loads((folder/"receipt.json").read_bytes())
        case=rec["case"]
        for name in ("layout","part","family"):
            require(owners.setdefault(case[name],case["split"])==case["split"],"Split leak")
        for f,k in (("tools.json","schema_sha256"),("calls.json","transcript"),("rows.parquet","rows")):
            require(sha(folder/f)==rec[k],"Changed checkpoint "+case["id"])
        for name,t in json.loads((folder/"tools.json").read_bytes()).items():
            require(bank.setdefault(name,t)==t,"Conflicting tool")
        rows=pq.ParquetFile(folder/"rows.parquet").read().to_pylist()
        for row,n in zip(rows,rec["lengths"],strict=True):
            require(row["board_id"]==case["id"] and row["split"]==case["split"] and n<=4096,"Wrong row")
            writer.add(row)
            if row["images"] and not sample and case["split"]=="train":
                sample=row["images"][0]["bytes"]
        for call in json.loads((folder/"calls.json").read_bytes()):
            action=call["name"]
            if "dry_run" in call["arguments"]:
                action+="/preview" if call["arguments"]["dry_run"] else "/commit"
            actions[case["split"]][action]+=1
        records.append(rec)
    require(bool(records),"No verified exercises")
    stats=writer.finish()
    summary=report(records)
    stats.update(coverage=summary,actions=actions,excluded=len(rejections),
        rejected_by_group=Counter(x["case"]["group"] for x in rejections),
        rejected_by_goal=Counter(x["case"]["goal"] for x in rejections),
        max_tokens=max(max(r["lengths"]) for r in records))
    train=summary["train"]
    goals={"exercises":1000,"distinct_saved_ids":250,"distinct_saved_layouts":120,"transfers":200,"lost_reply":100}
    shortfalls={k:target-train[k] for k,target in goals.items() if train[k]<target}
    for k in SPLITS[1:]:
        if summary[k]["exercises"]<100:
            shortfalls[k]=100-summary[k]["exercises"]
    stats["shortfalls"]=shortfalls
    write_json(public/"kipilot/tools.json",list(bank.values()))
    write_json(public/"coverage.json",stats)
    write_json(public/"sources.json",dict(metadata,tool_sha256=sha(public/"kipilot/tools.json"),
                 kicad_versions=sorted({r["version"] for r in records})))
    write_json(review/"rejected.json",rejections)
    write_json(review/"exercises.json",records)
    if sample:
        (public/"example.png").write_bytes(sample)
    shutil.copyfile(LIB/"LICENSE.md",public/"OOMP-LICENSE.md")
    meta=dict(license="cc-by-sa-4.0",language=["en"],tags=["kicad","electronics","tool-calling","multimodal"],
              configs=[dict(config_name="practical",data_files=[
                 dict(split=k,path=f"data/practical/{k}-*.parquet") for k in SPLITS if summary[k]["exercises"]])])
    card="---\n"+yaml.safe_dump(meta,sort_keys=False)+"---\n\n# Practical KiCad with OOMP · pilot v3\n\n"
    card+=f"{len(records)} exercises produced {stats['examples']} conversation fragments with {stats['images']} schematic crops. "
    card+="The table counts unique exercises. Only verified saved primaries count towards ID and layout coverage.\n\n"
    card+="| Split | Exercises | Saved | IDs | Layouts | PCB transfers | Lost replies |\n|---|---:|---:|---:|---:|---:|---:|\n"
    for k,s in summary.items():
        card+=f"| {k} | {s['exercises']} | {s['saved']} | {s['distinct_saved_ids']} | {s['distinct_saved_layouts']} | {s['transfers']} | {s['lost_reply']} |\n"
    card+="\n| Primary class | Train target | Train | Validation | Test |\n|---|---:|---:|---:|---:|\n"
    for g,num in QUOTAS.items():
        card+=f"| {g} | {num} | "+" | ".join(str(summary[s]["group"].get(g,0)) for s in SPLITS)+" |\n"
    card+=f"\n{len(rejections)} rejected attempts. Remaining shortfalls {compact(shortfalls)}. "
    card+="See coverage.json for counts by part, layout, pin count, fault, action and split. "
    if sample:
        card+="\n\n![Training fixture before repair](example.png)\n"
    card+="""
## Training and evaluation

Use after the unchanged KiCad curriculum and before advanced layout. Load the practical config.
Use only train for supervision. Keep board_id fragments together. Resolve tool_names from
kipilot/tools.json, split names on the first double underscore, parse function.arguments as JSON
and attach PNGs at the user image markers. Mask every role except assistant. The local Qwen
processor counted the serialized menus and images with a 4,096 token cap. Tool results may be
excerpts. Hidden fixture setup and offline pin checks are excluded from the chat.

The source is the OOMP component library with read-only catalog and aggregate project usage,
the KiCad 10.99 CLI, KiPilot MCP 0.4.0 and the training monitor's scoped adapter.
See sources.json for version hashes and OOMP-LICENSE.md for attribution.
Exercises are generated unpowered contact fixtures. They test lookup, endpoint geometry,
minimal repair, preserving existing references, and checking fresh PCB transfers.
They do not establish suitability under power, complete routing, production readiness or
general proficiency on complex designs. Some checks intentionally report unresolved violations.
Layouts refer to machine-solder geometry from the sampling table. Shared fixture resistors
are counted separately. Training uses single or parallel probe paths, validation a series
chain, and test a branched probe. Repeated templates limit independence.

Score diagnosis, minimal action, exact saved connectivity, preservation, transfer and truthful
blocking separately. Compare against the unchanged base on validation with identical tools
and permissions. Keep test sealed until final evaluation. No benchmark solutions were used.
"""
    (public/"README.md").write_text(card,encoding="utf8")
    checksums(public)
    return dict(exercises=len(records),rows=stats["examples"],shortfalls=shortfalls,
                max_tokens=stats["max_tokens"],sha256=sha(public/"SHA256SUMS"))
