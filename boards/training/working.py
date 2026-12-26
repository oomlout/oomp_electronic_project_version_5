"""Entry point for the two foreground batch launchers on the Observatory GPU host."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from data import digest, files, read, release

HERE=Path(__file__).resolve().parent
MONITOR=Path(os.environ.get("KICAD_MONITOR",r"C:\od\OneDrive\docs\ai_training_web_monitor"))
sys.path.insert(0,str(MONITOR))


def check_code(plan):
    for name,sha in plan["implementation"].items():
        if digest(HERE/name)!=sha:
            raise RuntimeError("Trainer source changed: "+name)


def dependencies():
    # Do not upgrade anything in the shared seed environment.
    target=Path(os.environ["LOCALAPPDATA"])/"OOMP"/("kicad-reader-"+sys.implementation.cache_tag)
    sys.path.insert(1,str(target))
    for name,requirement in [("pyarrow","pyarrow==22.0.0"),("PIL","Pillow==12.1.1")]:
        if importlib.util.find_spec(name) is None:
            print("Installing optional reader dependency",requirement,"in",target,flush=True)
            subprocess.run([sys.executable,"-m","pip","install","--disable-pip-version-check","--only-binary=:all:",
                            "--no-deps","--target",str(target),requirement],check=True)
            importlib.invalidate_caches()
    if importlib.util.find_spec("torchvision") is None:
        print("Installing torchvision matching the registered CUDA 12.8 seed",flush=True)
        subprocess.run([sys.executable,"-m","pip","install","--disable-pip-version-check","--only-binary=:all:",
                        "--no-deps","--target",str(target),"--index-url","https://download.pytorch.org/whl/cu128",
                        "torchvision==0.25.0+cu128"],check=True)
        importlib.invalidate_caches()


def prepare_data(root,plan):
    # Copy verified immutable inputs once to the host to avoid random reads over SMB.
    cache=Path(plan["input_cache"])/plan["digest"]
    entries=list(files(root))
    cache.mkdir(exist_ok=True,parents=True)
    for i,(name,sha) in enumerate(entries,1):
        dst=cache/name
        if not dst.is_file() or digest(dst)!=sha:
            dst.parent.mkdir(parents=True,exist_ok=True)
            tmp=dst.with_suffix(".partial")
            shutil.copyfile(root/name,tmp)
            if digest(tmp)!=sha:
                raise ValueError(f"Dataset checksum mismatch for {name}")
            tmp.replace(dst)
        if i%20==0 or i==len(entries):
            print(f"Verified {i}/{len(entries)} release files",flush=True)
    shutil.copyfile(root/"SHA256SUMS",cache/"SHA256SUMS")
    if digest(cache/"SHA256SUMS")!=plan["digest"]:
        raise ValueError("Release changed during setup")
    return cache


def check_run(store,plan,phase):
    ref=plan["runs"][phase]
    record=store.run(ref["id"])
    config=record["config"]
    if record.get("agent_request_sha256")!=ref["request_sha256"] or record["model_id"]!="qwen3.5-9b":
        raise RuntimeError("Run package mismatch")
    if any(config.get(k)!=v for k,v in ref["settings"].items()) or config["dataset_ids"]!=[plan["dataset_id"]]:
        raise RuntimeError("Run settings differ from the frozen plan")
    if record["serial"]!=ref["serial"] or record["required_bytes"]!=ref["required_bytes"]:
        raise RuntimeError("Incorrect serial or disk reservation")
    return record


def parent_phase(phase,plan):
    if phase=="refiner":
        return "coarse"
    if phase=="coarse" and "foundation" in plan["runs"]:
        return "foundation"


def starter(phase,plan):
    from launcher import queue_lock
    from console_supervisor import supervise_console
    from monitor import Store, ACTIVE
    import urllib.request
    with urllib.request.urlopen("http://127.0.0.1:8882/api/health",timeout=6) as response:
        if json.load(response).get("service")!="training-observatory":
            raise RuntimeError("Start the local Training Observatory first")
    store=Store()
    with queue_lock():
        active=[r["id"] for r in store.runs() if r["status"] in ACTIVE]
        if active:
            raise RuntimeError("Another monitored run is active. Check the dashboard: "+str(active))
        first="foundation" if "foundation" in plan["runs"] else "coarse"
        for step in (["smoke",phase] if phase==first and "smoke" in plan["runs"] else [phase]):
            rec=check_run(store,plan,step)
            if rec["status"]=="completed":
                print("Already completed",rec["id"])
                continue
            if rec["status"] not in ("queued","paused"):
                raise RuntimeError("Review this run in the monitor before continuing: "+rec["status"])
            parent=parent_phase(step,plan)
            if parent and check_run(store,plan,parent)["status"]!="completed":
                raise RuntimeError("Complete train_"+parent+".bat first.")
            folder=store.root/"runs"/rec["id"]
            flag=folder/"STOP-KICAD"
            if flag.exists():
                flag.rename(folder/("STOP-acknowledged-"+str(time.time_ns())))
            with (folder/"console.log").open("a",encoding="utf8") as f:
                code=supervise_console([sys.executable,"-u",str(HERE/"working.py"),step,"--worker"],
                     cwd=str(HERE),log=f,label=rec["id"],interval=30,request_stop=lambda:flag.touch())
            if code or store.run(rec["id"])["status"]!="completed":
                return code or 1
        return 0


def worker(phase,plan):
    from monitor import Store
    import qwen_seed
    store=Store()
    rec=check_run(store,plan,phase)
    cfg=rec["config"]
    print("Preflight",rec["id"],"with",sys.executable,flush=True)
    import hashlib
    contract=json.dumps(plan["implementation"],sort_keys=True,separators=(",",":")).encode()
    if hashlib.sha256(contract).hexdigest()!=cfg["trainer_sha256"] or cfg["release_sha256"]!=plan["digest"]:
        raise RuntimeError("Training code or release differs from registered settings")
    if qwen_seed.REVISION!=cfg["base_revision"] or digest(MONITOR/"qwen_seed.py")!=plan["seed_loader"]:
        raise RuntimeError("Seed loader or revision changed")
    dependencies()
    import trainer
    source=release(HERE.parent,plan["digest"])
    root=prepare_data(source,plan)
    parent=None
    parent_name=parent_phase(phase,plan)
    if parent_name:
        prior=check_run(store,plan,parent_name)
        if prior["status"]!="completed" or cfg["parent_run"]!=prior["id"]:
            raise RuntimeError(parent_name+" adapter unavailable")
        parent=Path(prior["config"]["output_dir"])/"adapter"
        trainer.check_adapter(parent,prior["result"]["weights_sha256"])
    return trainer.run(store,rec,root,plan,parent)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("phase",choices=["smoke","foundation","coarse","refiner"])
    parser.add_argument("--worker",action="store_true")
    opts=parser.parse_args()
    plan=read(HERE/"plan.json")
    check_code(plan)
    if opts.worker:
        return worker(opts.phase,plan)
    if opts.phase=="smoke":
        parser.error("The first launcher manages the isolated smoke check")
    return starter(opts.phase,plan)


if __name__=="__main__":
    sys.exit(main())
