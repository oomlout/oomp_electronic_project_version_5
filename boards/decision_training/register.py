"""Install manual launchers and register immutable v4 releases. No model imports."""
import argparse,hashlib,json
from collections import Counter
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.error import HTTPError
import pyarrow.parquet as pq
from .sources import ROOT,WORK,OUT,read,write,sha

BASE="http://aitraining.bv:8882"
MONITOR=Path(r"C:\od\OneDrive\docs\ai_training_web_monitor")
SRC=ROOT/"boards/training"
MODEL="qwen3.5-9b"

def canonical(o):
    return json.dumps(o,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":")).encode()

def api(path,payload=None):
    if payload is not None and path not in ("/api/agent/datasets","/api/agent/runs"):
        raise ValueError("Only registration is supported")
    blob=canonical(payload) if payload is not None else None
    if blob and len(blob)>8388608:
        raise ValueError("Monitor payload too large")
    try:
        with urlopen(Request(BASE+path,data=blob,headers={"Content-Type":"application/json"}),timeout=100) as res:
            return json.load(res)
    except HTTPError as e:
        raise RuntimeError(f"{path} {e.code} {e.read().decode()[:1100]}") from e

def install(out,phase):
    dest=out/"kicad_trainer"
    dest.mkdir(exist_ok=True)
    def edit(name,changes):
        body=(SRC/name).read_text("utf8")
        for old,new in changes:
            if body.count(old)!=1:
                raise ValueError("Review changed launcher template "+name+" at "+old)
            body=body.replace(old,new)
        (dest/name).write_text(body,encoding="utf8",newline="\n")
        return sha(dest/name)
    worker=edit("working.py",[
        ('choices=["smoke","foundation","coarse","refiner"]',f'choices=["{phase}"]'),
        ('        first="foundation" if "foundation" in plan["runs"] else "coarse"\n'
         '        for step in (["smoke",phase] if phase==first and "smoke" in plan["runs"] else [phase]):',
         '        for step in [phase]:')])
    trainer=edit("trainer.py",[
        ('    preview=next(selected(root,"train",dict(cfg,phase="smoke")))\n    encode(proc,tools,preview)',
         '    tools["__scoped__"]={t["function"]["name"]:t for t in read(root/"kipilot/scoped.json")}'),
        ('for split in (["validation","test"] if cfg["phase"]=="refiner" else ["validation"]):',
         'for split in ["validation"]:')])
    data=edit("data.py",[
        ('    msgs=[]','    scoped=r["subset"] in ("decisions","replay")\n'
         '    if scoped:\n        tools=tools["__scoped__"]\n    msgs=[]'),
        ('    data["labels"]=labels[None]','    if scoped:\n        labels[:spans[-1][0]]=-100\n    data["labels"]=labels[None]'),
        ('    end=tok.convert_tokens_to_ids("<|im_end|>")',
         '    short=tok.encode("<|im_start|>assistant\\n",add_special_tokens=False)\n    end=tok.convert_tokens_to_ids("<|im_end|>")'),
        ('        if tokens[i:i+len(header)]!=header:\n            continue\n        a=i+len(header)',
         '        if tokens[i:i+len(header)]==header:\n            a=i+len(header)\n'
         '        elif tokens[i:i+len(short)]==short:\n            a=i+len(short)\n        else:\n            continue')])
    batch=(SRC/"train_foundation.bat").read_text("utf8").replace("foundation",phase)
    (out/f"train_{phase}.bat").write_text(batch,encoding="ascii",newline="\r\n")
    return {"working.py":worker,"trainer.py":trainer,"data.py":data}

def register(phase):
    out=OUT/("decision-v4-"+phase)
    root=out/"training-input"
    cache=out/"setup"
    receipt=out/"kicad_trainer/plan.json"
    if receipt.exists():
        print("Already registered",read(receipt)["runs"][phase]["id"])
        return
    meta=read(out/"COMPLETE.json")
    h=meta["release_sha256"]
    if sha(root/"SHA256SUMS")!=h or meta["phase"]!=phase:
        raise ValueError("Release changed")
    guide=api("/api/agent-guide")
    info=guide["creation"]
    if not info["enabled"] or info["starts_training"] or info["result"]!="queued":
        raise ValueError("Need a registration-only API")
    seed=next(s for s in info["seeds"] if s["model_id"]==MODEL)
    if seed["manifest_sha256"]!=sha(MONITOR/"data/seeds/qwen3.5-9b.json"):
        raise ValueError("Different seed manifest")
    pilot=phase=="pilot"
    did="oomp-kicad-v4-"+phase+"-"+h[:16]
    plan=dict(dataset_id=did,digest=h,runs={},input_cache=r"L:\oomp_lego\agent_inputs\kicad",
        implementation=install(out,phase),seed_loader=sha(MONITOR/"qwen_seed.py"))
    tasks=Counter()
    for f in sorted((root/"data").glob("*/validation-*.parquet")):
        with pq.ParquetFile(f) as pf:
            for batch in pf.iter_batches(columns=["task"],use_threads=False):
                tasks.update(batch.column(0).to_pylist())
    write(cache/"validation-inventory.json",tasks)
    cap=4
    name="KiCad with OOMP v4 "+phase
    n=meta["counts"]["train"]
    goal=("Choose the next supported action, recover after uncertain writes and stop on insufficient evidence."
          if pilot else "Combine OOMP component and project research, KiPilot control, schematic and PCB repair with scoped next-action practice.")
    desc=dict(schema_version=1,id=did,name=name,version=h,modality="multimodal",
        description=goal+" Browse selected prompts and final targets. Intervening tool history lives in the Parquet files.",
        learning_goal=goal,composition=f"{meta['exercises']} unpowered contact exercises and "+
            ("a selection of compatible joint tasks." if pilot else "the entire earlier joint supervised release. Preference pairs are separate."),
        sample_unit="One conversation with optional images and a tool menu.",counts=meta["counts"],
        count_unit="Conversations before token filtering.",
        preprocessing="Use native Qwen tool calls. Supervise the last assistant decision in scoped tasks and all assistant responses in original joint tasks. Skip entire rows over 4096 tokens.",
        label_provenance="KiCad XML netlists, installed OOMP library geometry, synthetic observations and earlier saved CAD reconstructions.",
        source="KiCad with OOMP release SHA256SUMS "+h,
        split_policy="Keep contact exercises and their primary pad layouts together. Reuse original project splits for earlier tasks.",
        evaluation="Fixed validation panel after training. Reserve test for later independent work.",
        license="See source-specific rights and OOMP attribution in the release.",
        limitations=["The tasks do not establish electrical or manufacturing validity.","Templates may recur across splits. No live tool execution."],
        fingerprint=h)
    cat=dict(description=desc,examples=read(WORK/(phase+"_examples.json")))
    write(cache/"catalog.json",cat)
    if did not in info["datasets"]:
        write(cache/"dataset-receipt.json",api("/api/agent/datasets",cat))
    print("Dataset registered",did,flush=True)
    p=json.loads(next(x["content"] for x in guide["documents"] if x["path"]=="templates/qwen35-run.json"))
    p.update(model_id=MODEL,request_id=did+"-v1",slug="kicad-v4-"+phase+"-"+h[:10],
        task_name=name,required_bytes=12*1024**3)
    cfg=p["config"]
    cfg.pop("failure_retention_version",None)
    cfg.update(phase=phase,focus=[],train_rows=n,gradient_accumulation=8,
        learning_rate=2e-5 if pilot else 5e-5,gradient_clip=1.0,weight_decay=0.01,
        save_every=64 if pilot else 500,seed=42,max_tokens=4096,
        loss_mask="last assistant decision for scoped examples, all assistant turns for prior joint conversations",
        eval_per_task=cap,panels=dict(validation=sum(min(v,cap) for v in tasks.values())),new_tokens=256,
        release_sha256=h,trainer_sha256=hashlib.sha256(canonical(plan["implementation"])).hexdigest(),
        modality="images and text",evaluation="greedy final turn plus assistant token loss",
        validation="fixed panel after one pass",parent_run="shared-seed")
    d=p["description"]
    start="Start a fresh rank-8 adapter from the pinned Qwen3.5-9B seed. Keep the base and vision encoder frozen. This run is independent."
    d.update(dataset_ids=[did],explanation=goal+" The trainer reads static examples and does not call MCP servers.",
        start_explanation=start,evaluation_explanation="After the pass, use up to four validation rows per task for assistant loss and greedy final-turn diagnostics. Skip rows over 4096 tokens. Leave test sealed.",
        launches=[],launch_note=f"Run train_{phase}.bat manually on the training host.",launch_directory=str(out),
        recovery="Use Ctrl+C once to pause at an optimizer boundary. Resume a cooperative pause with the same batch. Review hard failures separately.",
        classification_confidence=dict(status="not_applicable",reason="Open-ended function calls and text responses."))
    d["stages"][0].update(id=phase,name=name,summary=goal,explanation=start+" "+goal,
        input=f"{n} candidate conversations before token filtering with tools and optional images.",
        output="A PEFT adapter, loss metrics and validation diagnostics.",
        stopping="One pass at a constant learning rate followed by a validation panel.",
        stopping_plain_language="Visit the training split once and save the adapter.",
        stopping_example="Illustration only: the last batch triggers saving and validation.",
        metric_keys=["train.loss","validation.loss"])
    d["end_condition"].update(description="One pass with no adaptive stopping. Reload the saved adapter for validation.",
        plain_language="Finish the workload once. Deployment needs separate review.",
        example="Illustration only: the run ends after the saved adapter is scored.")
    d["metric_explanations"]["validation.loss"]["run_context"]="Measure supervised tokens in the fixed validation panel once."
    d["metric_explanations"]["test.loss"]["run_context"]="No test observations are scheduled."
    d["live_explanations"]["steps"].update(run_context="Accumulate eight eligible rows or a final partial group.",
        plain_language="Count optimizer updates.",example="Illustration only: eight eligible rows produce an update.")
    d["live_explanations"]["plateau"].update(run_context="One fixed pass without a patience rule.",
        plain_language="Flat loss does not end the run early.")
    d["validation_failures"]["capture_policy"]="Keep every empty answer and final mismatch in complete reports for the validation panel."
    for rule in d["validation_failures"]["rules"]:
        rule["run_context"]="Greedy final assistant turn with visible history and up to 256 generated tokens. Exact text includes tool markup."
    write(cache/"run.json",p)
    result=api("/api/agent/runs",p)
    write(cache/"run-receipt.json",result)
    plan["runs"][phase]=dict(id=result["id"],serial=result["serial"],settings=cfg,
        required_bytes=p["required_bytes"],request_sha256=hashlib.sha256(canonical(p)).hexdigest())
    write(receipt,plan)
    print(result,flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("phase",choices=["pilot","full"])
    register(ap.parse_args().phase)
