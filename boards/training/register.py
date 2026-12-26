"""Register a frozen KiCad training group. Never starts a trainer or benchmark."""
from pathlib import Path
import hashlib
import json
from urllib.request import urlopen,Request
from urllib.error import HTTPError
import argparse
import shutil
from data import read,save,digest,FOCUS,release,workload

HERE=Path(__file__).resolve().parent
MONITOR=Path(r"C:\od\OneDrive\docs\ai_training_web_monitor")
BASE="http://aitraining.bv:8882"
MODEL="qwen3.5-9b"
CODE=["data.py","trainer.py","working.py"]
NAMES={"smoke":"Check KiCad images and adapter reload", "coarse":"Learn KiCad circuits and KiPilot controls",
       "refiner":"Refine KiCad routing and circuit repairs"}
CURRICULUM=("smoke","foundation","coarse","refiner")
ORDER="Run train_foundation.bat, train_coarse.bat and train_refiner.bat in order on the training host."


def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False,ensure_ascii=False).encode()


def api(path,payload=None):
    blob=None if payload is None else canonical(payload)
    if blob and len(blob)>8388608:
        raise ValueError("Monitor request too large")
    try:
        with urlopen(Request(BASE+path,data=blob,headers={"Content-Type":"application/json"}),timeout=100) as res:
            return json.load(res)
    except HTTPError as e:
        raise RuntimeError(f"{path} {e.code} {e.read().decode()[:1200]}") from e


def package(template,plan,counts,phase,parent):
    smoke=phase=="smoke"
    refine=phase=="refiner"
    cap=1 if smoke else 12
    key=plan["dataset_id"]
    name="Learn KiCad from a blank project" if phase=="foundation" else NAMES[phase]
    p=json.loads(template)
    p.update(model_id=MODEL,request_id=key+"-"+phase+"-v1",slug="kicad-"+phase+"-v1",
             task_name=name,required_bytes=(3 if smoke else 12)*1024**3)
    train_rows=1 if smoke else sum(n for task,n in counts["train"].items() if not refine or task in FOCUS)
    panels={s:1 if smoke else sum(min(cap,n) for n in counts[s].values()) for s in ["validation","test"]}
    extended=plan.get("curriculum",False)
    if extended and not smoke:
        design,practice=workload(counts["train"],phase)
        train_rows=design+practice
        if phase=="foundation":
            panels={s:sum(min(cap,n) for task,n in counts[s].items() if task.startswith("basic_")) for s in panels}
    cfg=p["config"]
    cfg.pop("failure_retention_version",None)
    cfg.update(phase=phase,focus=sorted(FOCUS) if refine else [],train_rows=train_rows,
        gradient_accumulation=1 if smoke else 8,learning_rate=0.00002 if refine else 0.0001,
        gradient_clip=1.0,weight_decay=0.01,save_every=500,seed=43 if refine else 42,
        max_tokens=4096,loss_mask="assistant responses including tool calls and end tokens",
        eval_per_task=cap,panels=panels,new_tokens=256,release_sha256=plan["digest"],
        trainer_sha256=hashlib.sha256(canonical(plan["implementation"])).hexdigest(),
        modality="images and text",evaluation="greedy final turn plus assistant token loss",
        validation="fixed panel after one pass",parent_run=parent or "shared-seed")
    d=p["description"]
    start=("Load the completed coarse adapter after verifying its recorded SHA-256. Start a fresh optimizer at one fifth of the coarse learning rate."
           if refine else "Start with a fresh rank-8 language adapter on the pinned Qwen3.5-9B seed. The smoke weights never initialize the main pass.")
    goal=("Check one two-image route example with a single update, save and reload, then evaluate one validation example." if smoke else
          "Concentrate on bent wires and routes, vias, cross-domain repair, changed net names and assignment problems." if refine else
          "Learn schematic reading, copper interpretation, review and KiPilot tool calls across all seven subsets.")
    stop=("Validate and then score the untouched test panel once." if refine else "Validate the adapter. The held-out test is reserved for the refiner.")
    if extended:
        p["slug"]="kicad-"+phase+"-"+plan["digest"][:10]
        if not smoke:
            cfg.update(curriculum=True,practice_rows=practice,available_basics=workload(counts["train"],"foundation")[1],
                       learning_rate={"foundation":1e-4,"coarse":5e-5,"refiner":2e-5}[phase])
            if phase=="foundation":
                start="Start with a fresh rank-8 language adapter on the pinned Qwen3.5-9B seed."
                goal="Start with project creation, symbols, wiring, PCB practice, verification and recovery."
            else:
                start=f"Load the verified {parent} adapter and reset the optimizer."
                goal=("Learn across the original design tasks." if not refine else goal)+f" Include {practice} practice conversations for retention."
    d.update(dataset_ids=[key],explanation=goal+" Use real sheet crops and simplified drawings where available. Observations are synthetic. No call executes in KiCad.",
        start_explanation=start+" Keep the vision encoder and 4-bit base frozen. Use the Qwen multimodal processor and the seed chat template.",
        evaluation_explanation=("Use one validation conversation." if smoke else
            "Use the first 12 rows per task in each applicable evaluation split, or all when fewer exist. ")+
            " Report assistant-token loss and greedy final-turn diagnostics. Skip intact conversations exceeding 4096 tokens. "+stop,
        recovery="Ctrl+C during fitting saves a cooperative pause at an optimizer boundary. Relaunch the same batch to restore that paused run. A hard failure needs review.",
        launch_note="Run train_coarse.bat on the training host for the smoke check and main pass. Then run train_refiner.bat separately.",
        classification_confidence=dict(status="not_applicable",reason="Open-ended tool calls and text generation, without a fixed list of classes."))
    if extended:
        d.update(launch_note=ORDER,explanation=goal+" Recorded excerpts and synthetic examples use KiPilot schemas. All training is offline.")
    stage=d["stages"][0]
    stage.update(id=phase,name=name,summary=goal,explanation=start+" "+goal,
        input=f"{train_rows} candidate training conversations before the 4096-token limit, optional PNGs and KiPilot tools.",
        output="A verified PEFT adapter, loss metrics and complete diagnostic cases.",
        stopping="One pass over the selected training records with constant learning rate. "+stop,
        stopping_plain_language="Finish the fixed workload once and reload the saved adapter for checks.",
        stopping_example="Illustration only: after the last batch, measure held-out answer loss.",
        metric_keys=["train.loss","validation.loss"]+(["test.loss"] if refine else []))
    d["end_condition"].update(description="One pass, one candidate and no adaptive stopping. "+stop,
         plain_language="Finish the selected tasks and check the saved result. Approval needs separate review.",
         example="Illustration only: finishing one pass triggers the final checks.")
    d["metric_explanations"]["validation.loss"]["run_context"]="Check all eligible assistant tokens in the fixed validation panel after the pass. There is one candidate."
    d["metric_explanations"]["test.loss"]["run_context"]="Only the refiner evaluates the held-out panel. No test observations are expected from earlier stages."
    d["live_explanations"]["steps"].update(run_context=f"An update accumulates {cfg['gradient_accumulation']} conversations or a final partial group.",
        plain_language="Count actual optimizer updates, excluding skipped examples.",example="Illustration only: one full group produces one update.")
    d["live_explanations"]["plateau"].update(run_context="One pass with no patience rule. "+stop,
        plain_language="Flat loss does not end the pass early.")
    d["validation_failures"]["capture_policy"]="Keep every missing answer and final-turn mismatch in separate complete language reports for the single evaluation per split."
    for rule in d["validation_failures"]["rules"]:
        rule["run_context"]="Greedy final assistant turn with the provided observation history and up to 256 new tokens. Exact text includes tool markup."
    return p


def register(root,cache,apply,extended=False,include_smoke=True):
    phases=CURRICULUM if extended else tuple(NAMES)
    batches=["train_"+s+".bat" for s in phases[1:]]
    if not include_smoke:
        phases=phases[1:]
    if extended and (root/"kicad_trainer/plan.json").exists():
        raise ValueError("This training folder already has a plan")
    guide=api("/api/agent-guide")
    if not guide["creation"]["enabled"] or guide["creation"]["starts_training"]:
        raise ValueError("Unexpected API behavior")
    seed=next(s for s in guide["creation"]["seeds"] if s["model_id"]==MODEL)
    if seed["manifest_sha256"]!=digest(MONITOR/"data/seeds/qwen3.5-9b.json"):
        raise ValueError("Different seed receipt on this host")
    templates={x["path"]:x["content"] for x in guide["documents"]}
    cat=read(cache/"catalog.json")
    counts=read(cache/"counts.json")
    if extended != bool(workload(counts["train"],"foundation")[1]):
        raise ValueError("Wrong training mode for this release")
    version=cat["description"]["version"]
    folder=release(root,version)
    did=cat["description"]["id"]
    plan=dict(dataset_id=did,digest=version,runs={},input_cache=r"L:\oomp_lego\agent_inputs\kicad",
              implementation={n:digest(HERE/n) for n in CODE},seed_loader=digest(MONITOR/"qwen_seed.py"))
    print("Host registration",folder.name,did,flush=True)
    if extended:
        plan["curriculum"]=True
    if did not in guide["creation"]["datasets"]:
        if not apply:
            print("Dataset registration required")
            return
        print(api("/api/agent/datasets",cat),flush=True)
    desc=api("/api/dataset?id="+did)
    if did not in str(desc) or version not in str(desc):
        raise ValueError("Catalog version mismatch")
    for i,phase in enumerate(phases):
        parent=plan["runs"][phases[i-1]]["id"] if i and phases[i-1]!="smoke" else None
        p=package(templates["templates/qwen35-run.json"],plan,counts,phase,parent)
        file=cache/(phase+".json")
        if (cache/"receipt.json").exists() and phase in read(cache/"receipt.json")["runs"] and read(file)!=p:
            raise RuntimeError("Previously registered settings changed")
        save(file,p)
        if include_smoke or not apply:
            checked=api("/api/agent/validate",p)
            print(phase,checked,flush=True)
        if not apply:
            plan["runs"][phase]=dict(id="coarse-preview")
            continue
        result=api("/api/agent/runs",p)
        plan["runs"][phase]=dict(id=result["id"],serial=result["serial"],settings=p["config"],
            required_bytes=p["required_bytes"],request_sha256=hashlib.sha256(canonical(p)).hexdigest())
        save(cache/"receipt.json",plan)
        detail=api(result["detail"])["run"]
        if detail["agent_request_sha256"]!=plan["runs"][phase]["request_sha256"]:
            raise ValueError("Run digest mismatch")
        if not include_smoke and detail["status"]!="queued":
            raise RuntimeError("Unexpected registration state: "+detail["status"])
        print(result,flush=True)
    if not apply:
        return
    run_ids=[plan["runs"][s]["id"] for s in phases]
    g=json.loads(templates["templates/group.json"])
    g.update(id=did+"-v1",name="KiCad design and KiPilot control",project="OOMP electronics",relationship="lineage",
        purpose="Adapt the shared Qwen3.5-9B model to multimodal KiCad conversations.",
        explanation="The smoke check is independent. A broad pass supplies its adapter to a focused pass.",
        shared="Same frozen release, Qwen processor, assistant token masking and grouped board splits.",
        completion="Finish the smoke check, coarse pass and refinement, including adapter reload and final evaluation.",
        completion_plain_language="Each launch runs once. A separate engineering review decides whether to use the result.",
        completion_example="Illustration only: a successful coarse run allows the refiner to load its adapter.",
        launch_note="Use train_coarse.bat, then train_refiner.bat from the dataset share on the GPU host.",
        launches=[],run_ids=run_ids,links=[])
    for i,phase in enumerate(phases[:-1]):
        check=phase=="smoke"
        g["links"].append({"from":run_ids[i],"to":run_ids[i+1],
                           "kind":"scheduled_after" if check else "initializes",
                           "explanation":"The smoke check must succeed first. No weights transfer." if check else
                           f"The {phases[i+1]} stage loads the completed {phase} adapter with a fresh optimizer."})
    if extended:
        g.update(name="KiCad from first project to design repair",launch_note=ORDER,
                 explanation="After the independent smoke check each completed adapter initializes the next stage.",
                 completion="Complete smoke, foundation, coarse and refiner with adapter verification.")
    if not include_smoke:
        g.update(explanation="Foundation starts from Qwen3.5-9B. Coarse and refiner each inherit the previous adapter.",
                 completion="Complete foundation, coarse and refiner with adapter verification.")
    print(api("/api/agent/groups",g))
    plan["group"]=g["id"]
    save(cache/"receipt.json",plan)
    for name in batches:
        if (root/name).exists() and digest(root/name)!=digest(HERE/name):
            raise ValueError("Different batch file already exists")
    support=root/"kicad_trainer"
    support.mkdir(exist_ok=True)
    for n in CODE:
        shutil.copyfile(HERE/n,support/n)
    save(support/"plan.json",plan)
    for name in batches:
        shutil.copyfile(HERE/name,root/name)
    print("Installed",support,api("/api/workspace-health")["database"])


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--apply",action="store_true")
    parser.add_argument("--curriculum",type=Path,help="Dedicated prepared curriculum folder")
    parser.add_argument("--no-smoke",action="store_true",help="Register just the three curriculum stages")
    parser.add_argument("--local-monitor",action="store_true",help="Use the monitor computer's loopback API")
    args=parser.parse_args()
    if args.local_monitor:
        BASE="http://127.0.0.1:8882"
    if args.curriculum:
        register(args.curriculum,args.curriculum/"setup",args.apply,True,include_smoke=not args.no_smoke)
    elif args.no_smoke:
        parser.error("--no-smoke requires --curriculum")
    else:
        register(Path("E:/kicad_training"),Path("data_not_in_git/training-setup"),args.apply)
