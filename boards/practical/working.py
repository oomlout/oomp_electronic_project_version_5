"""Record and verify a resumable static practical stage. No training or upload."""
import argparse, hashlib, json, os, threading, time, tempfile, msvcrt, zipfile
from contextlib import contextmanager
from pathlib import Path
from random import Random
from dataset_generator.package import sha,write_json
from dataset_generator.kicad_with_oomp.release import PIN
from .plan import candidates,plan,pools,SPLITS,HERE
from .lab import Lab,Session,LOCAL,setup,require,compact,safe
from .exercise import build
from .publish import counter,checkpoint,publish
from .grade import verify_pcb,verify_sch
from . import joint,check_joint

OUT=Path("E:/kicad_with_oomp")
STATE=LOCAL/"joint-v3"


@contextmanager
def heartbeat(work):
    with (work/"build.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        end=threading.Event()
        start=time.monotonic()
        state=["Preflight"]
        def beat():
            while not end.wait(30):
                print(f"[{time.strftime('%H:%M:%S')}] {int(time.monotonic()-start)}s elapsed | {state[0]}",flush=True)
        thread=threading.Thread(target=beat,daemon=True)
        thread.start()
        try:
            yield state
        finally:
            end.set()
            thread.join()


def fingerprint(metadata):
    files=list(HERE.glob("*.py"))+list((LOCAL/"kicad-processor").glob("*"))
    return dict(metadata,source={p.name:sha(p) for p in files if p.is_file()},foundation=PIN)


def alternatives(c,parts,groups):
    yield c
    rng=Random(c["id"])
    bank=groups[c["split"],c["group"]]
    keys=sorted(bank)
    rng.shuffle(keys)
    count=0
    for layout in keys:
        choices=[name for name in bank[layout] if name!=c["part"] and int(parts[name]["pin_numbers"])<=
                 (8 if c["transfer"] else 16)]
        if not choices:
            continue
        name=rng.choice(choices)
        r=parts[name]
        n=int(r["pin_numbers"])
        yield dict(c,part=name,layout=layout,pins=n,contact=rng.randrange(n),
                   family=c["split"]+"-"+r["machine_pad_layout"],
                   variant=c["variant"] if r["hand_footprint"] else "machine")
        count+=1
        if count>=3:
            break


def replay(folder):
    rec=json.loads((folder/"receipt.json").read_bytes())
    proof=rec["proof"]
    for phase in ("before","after"):
        for name,h in proof[phase].items():
            require(Path(name).name==name and sha(folder/phase/name)==h,"Changed fixture")
    if proof.get("blocked"):
        require(not proof["after"],"Blocked task edited files")
        return
    import shutil
    with tempfile.TemporaryDirectory(dir=LOCAL) as tmp:
        dest=Path(tmp)
        for p in (folder/"after").glob("board.kicad_*"):
            shutil.copyfile(p,dest/p.name)
        groups=verify_sch(dest,proof["expected"])
        require(groups==proof["observed"],"Replay mismatch")
        if rec["case"]["transfer"]:
            expected=proof["expected"]
            verify_pcb(dest/"board.kicad_pcb",expected["parts"],groups,expected["pad_counts"])


def save_review(folders,path):
    with zipfile.ZipFile(path,"w",compression=zipfile.ZIP_DEFLATED) as bundle:
        for folder in folders:
            for p in folder.rglob("*"):
                if p.is_file() and p.suffix in (".json",".kicad_sch",".kicad_pcb",".kicad_pro",".rpt"):
                    bundle.write(p,(Path(folder.parent.name)/p.relative_to(folder)).as_posix())


def record(work,destination,smoke,status,inherited=None,parent=None):
    parts=candidates()
    groups=pools(parts,inherited)
    cases=list(plan(parts,inherited))
    if smoke:
        cases=[next(c for c in cases if c["split"]==s and c["goal"]==goal and c["pins"]<=4 and
                    c["transfer"]==tr and c["group"] in ("passives","optical","discrete"))
               for s,goal,tr in (("train","open_pin",True),("validation","blank",True),("test","blocked",False))]
    meta=fingerprint(setup(work))
    if parent:
        meta["joint_parent"]=parent
    source=work/"source.json"
    if source.exists():
        require(json.loads(source.read_bytes())==meta,"Source drift. Keep this checkpoint and start a new revision.")
    else:
        write_json(source,meta)
    write_json(work/"plan.json",cases)
    accepted=[]
    rejected=[]
    replays=set()
    bank={}
    streak=0
    status[0]="Loading local Qwen processor"
    print(status[0],flush=True)
    with counter() as measure:
        for i,c in enumerate(cases,1):
            if (work/"PAUSE").exists() or (not smoke and (OUT/"PAUSE").exists()):
                print("Paused at a checkpoint. Remove PAUSE and run the launcher again.")
                return
            status[0]=f"{i}/{len(cases)} {c['id']} {c['goal']} | {len(accepted)} accepted | {len(rejected)} rejected attempts"
            print(status[0],flush=True)
            folder=work/c["id"]
            folder.mkdir(exist_ok=True)
            success=False
            for attempt,test in enumerate(alternatives(c,parts,groups)):
                trial=folder/("attempt-"+str(attempt))
                trial.mkdir(exist_ok=True)
                if (trial/"rejected.json").exists():
                    rejected.append(json.loads((trial/"rejected.json").read_bytes()))
                    continue
                if not (trial/"receipt.json").exists():
                    # No client can address anything outside this private session.
                    with Session() as session:
                        lab=Lab(session,test,bank,work)
                        try:
                            proof=build(lab,parts[test["part"]],trial)
                            checkpoint(lab,proof,trial,measure)
                        except (ValueError,KeyError,StopIteration) as exc:
                            reason=str(exc)[:350] or type(exc).__name__
                            if "unavailable" in reason.lower() or "http error" in reason.lower():
                                raise RuntimeError("MCP unavailable. Resume with the same launcher.") from exc
                            try:
                                safe(reason)
                            except ValueError:
                                reason="Unsanitized source rejected"
                            reject=dict(case=test,reason=reason,attempt=attempt)
                            write_json(trial/"rejected.json",reject)
                            print("Excluded",test["part"],reason,flush=True)
                            rejected.append(reject)
                            continue
                rec=json.loads((trial/"receipt.json").read_bytes())
                require(rec["case"]==test,"Mismatched checkpoint")
                if c["goal"] not in replays:
                    replay(trial)
                    replays.add(c["goal"])
                accepted.append(trial)
                success=True
                break
            streak=0 if success else streak+1
            if streak>=4:
                raise RuntimeError("Four consecutive unfilled slots. Inspect rejected.json files before continuing.")
    status[0]="Writing Parquet, coverage, replay files and checksums"
    destination.mkdir(exist_ok=True,parents=True)
    summary=publish(accepted,destination,rejected,meta)
    save_review(accepted,destination/"review/fixtures.zip")
    require(not smoke or len(accepted)==len(cases),"Smoke exercise rejected")
    write_json(destination/"COMPLETE.json",dict(summary,review_sha256=sha(destination/"review/fixtures.zip")))
    print("Finished",destination,summary,flush=True)
    return True


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--build",action="store_true")
    mode.add_argument("--smoke",action="store_true")
    mode.add_argument("--replay",type=Path,help="Folder containing a receipt, before and after files")
    args=parser.parse_args()
    if args.replay:
        replay(args.replay.resolve(strict=True))
        print("Fixture verified")
        return
    if args.smoke:
        work=Path(tempfile.mkdtemp(prefix="pilot-test-",dir=LOCAL))
        dest=work/"output"
    else:
        require(OUT.is_dir(),"Reconnect E: to access the joint dataset")
        work=STATE
        dest=OUT/joint.TARGET
        if (dest/"COMPLETE.json").exists():
            print("Already complete. No data changed.",dest)
            return
        require(not dest.exists(),"Output folder exists without a completion receipt. Check it before resuming.")
        work.mkdir(exist_ok=True)
    print("KiCad with OOMP | checkpoints",work,"| output",dest,flush=True)
    with heartbeat(work) as status:
        if args.smoke:
            record(work,dest,True,status)
            return
        status[0]="Verifying the full KiCad with OOMP source"
        base,receipt=joint.source(OUT)
        print("Extending",base,"with",receipt["conversations"],"conversations and",receipt["pairs"],"pairs",flush=True)
        inherited=joint.component_splits(base)
        check_joint.check(inherited)
        stage=work/"extension"
        if not record(work,stage,False,status,inherited,receipt["manifest_sha256"]):
            return
        joint.merge(base,stage,OUT,status)


if __name__=="__main__":
    main()
