"""Host-only multimodal supervised tuning. Never execute model-generated calls."""
import json
import math
import os
from pathlib import Path
import random
import shutil
import sys
import threading
import time

import torch
from peft import get_peft_model_state_dict, set_peft_model_state_dict
from safetensors.torch import load_file
from transformers import AutoProcessor
from data import digest,encode,read,save,selected


def check_adapter(folder,sha):
    if digest(folder/"adapter_model.safetensors")!=sha:
        raise ValueError("Wrong parent adapter digest")


def restore(model,weights):
    before=get_peft_model_state_dict(model)
    if set(before)!=set(weights) or any(x.shape!=weights[k].shape for k,x in before.items()):
        raise ValueError("The saved adapter does not match the pinned seed")
    set_peft_model_state_dict(model,weights)
    loaded=get_peft_model_state_dict(model)
    if not all(torch.equal(x.detach().cpu(),weights[k].cpu()) for k,x in loaded.items()):
        raise ValueError("Adapter reload mismatch")


def load_processor(path):
    proc=AutoProcessor.from_pretrained(path,local_files_only=True,trust_remote_code=False)
    if not hasattr(proc,"image_processor") or not hasattr(proc,"tokenizer"):
        raise ValueError("Qwen vision processor is required")
    return proc


def loss_sum(model,batch):
    # Materialize vocabulary logits only where the next token is supervised.
    labels=batch["labels"][0]
    pos=(labels!=-100).nonzero().flatten()
    with torch.autocast("cuda",dtype=torch.bfloat16):
        logits=model(**{k:v for k,v in batch.items() if k!="labels"},use_cache=False,
                     logits_to_keep=pos-1).logits[0]
        loss=torch.nn.functional.cross_entropy(logits.float(),labels[pos],reduction="sum")
    if not torch.isfinite(loss):
        raise ValueError("Nonfinite token loss")
    return loss,len(pos)


def snapshot(folder,model,opt,state,contract):
    tmp=folder/"next.pt"
    torch.save(dict(contract=contract,weights=get_peft_model_state_dict(model),optimizer=opt.state_dict(),
                    cpu=torch.get_rng_state(),cuda=torch.cuda.get_rng_state(),python=random.getstate(),
                    progress=state),tmp)
    key=digest(tmp)
    dst=folder/f"recovery-{state['step']%2}-{state['step']}.pt"
    tmp.replace(dst)
    save(folder/"recovery.json",dict(name=dst.name,sha256=key))
    print("Recovery checkpoint",state["step"],key,flush=True)


def restart(folder,model,opt,contract):
    info=read(folder/"recovery.json")
    p=folder/info["name"]
    if digest(p)!=info["sha256"]:
        raise ValueError("Damaged recovery state")
    obj=torch.load(p,map_location="cpu",weights_only=True)
    if obj["contract"]!=contract:
        raise ValueError("Recovery belongs to a different run")
    restore(model,obj["weights"])
    opt.load_state_dict(obj["optimizer"])
    torch.set_rng_state(obj["cpu"])
    torch.cuda.set_rng_state(obj["cuda"])
    random.setstate(obj["python"])
    return obj["progress"]


def train(model,proc,tools,root,cfg,logger,progress,folder,flag,contract,recover):
    params=[p for p in model.parameters() if p.requires_grad]
    opt=torch.optim.AdamW(params,lr=cfg["learning_rate"],weight_decay=cfg["weight_decay"])
    state=dict(step=0,rows=0,trained=0,tokens=0,excluded=0)
    if recover:
        state=restart(folder,model,opt,contract)
    model.train()
    opt.zero_grad(set_to_none=True)
    window=0
    total=0.
    n=0
    def update():
        nonlocal window,total,n
        for p in params:
            if p.grad is not None:
                p.grad.div_(n)
        norm=torch.nn.utils.clip_grad_norm_(params,cfg["gradient_clip"],error_if_nonfinite=True)
        if not state["step"] and float(norm)==0:
            raise ValueError("No adapter gradient")
        opt.step()
        opt.zero_grad(set_to_none=True)
        state["step"]+=1
        step=state["step"]
        progress.update(step=step,completed=state["rows"],total=cfg["train_rows"],epoch=1)
        if step==1 or step%10==0 or state["rows"]==cfg["train_rows"]:
            print(f"[{cfg['phase']}] {state['rows']}/{cfg['train_rows']} rows | update {step} | loss {total/n:.5f} | excluded {state['excluded']}",flush=True)
            logger.log(step,{"train.loss":total/n},stage=cfg["phase"])
        if step%cfg["save_every"]==0 or flag.exists():
            snapshot(folder,model,opt,state,contract)
        window=0
        total=0.
        n=0
    for i,r in enumerate(selected(root,"train",cfg)):
        if i<state["rows"]:
            continue
        batch,_=encode(proc,tools,r)
        state["rows"]+=1
        if batch["input_ids"].shape[1]>cfg["max_tokens"]:
            state["excluded"]+=1
            continue
        batch=batch.to("cuda")
        loss,num=loss_sum(model,batch)
        loss.backward()
        total+=float(loss.detach())
        n+=num
        state["tokens"]+=num
        state["trained"]+=1
        window+=1
        if window==cfg["gradient_accumulation"]:
            update()
            if flag.exists():
                logger.finish("paused",**state)
                return
    if window:
        update()
    if not state["step"] or state["rows"]!=cfg["train_rows"]:
        raise ValueError("No usable examples or wrong training population")
    snapshot(folder,model,opt,state,contract)
    return state


@torch.no_grad()
def evaluate(model,proc,tools,root,cfg,logger,progress,split,weights,step,evidence):
    model.eval()
    loss=tokens=skipped=0
    outputs=[]
    cases={"empty":[],"mismatch":[]}
    progress.update(phase=split,completed=0,total=cfg["panels"][split])
    for r in selected(root,split,cfg):
        batch,(a,b)=encode(proc,tools,r)
        if batch["input_ids"].size(1)>cfg["max_tokens"]:
            skipped+=1
            continue
        batch=batch.to("cuda")
        value,n=loss_sum(model,batch)
        tokens+=n
        loss+=float(value)
        # End the inference prompt immediately before the final supervised answer.
        prompt={k:(v[:,:a] if k in ("input_ids","attention_mask","token_type_ids","mm_token_type_ids") else v)
                for k,v in batch.items() if k!="labels"}
        generated=model.generate(**prompt,max_new_tokens=cfg["new_tokens"],do_sample=False,use_cache=True)
        def decode(x):
            return proc.tokenizer.decode(x,skip_special_tokens=False).split("<|im_end|>")[0].strip()
        expected=decode(batch["input_ids"][0,a:b-1])
        actual=decode(generated[0,a:])
        outputs.append(dict(id=r["id"],task=r["task"],expected=expected,actual=actual,
                            token_count=n,loss_sum=float(value)))
        for rule,fail in (("empty",not actual),("mismatch",actual!=expected)):
            if fail:
                cases[rule].append(dict(id=r["id"],title=r["task"],category=rule,
                    expected=expected,actual=actual,reason="Empty generation" if rule=="empty" else "Different final answer",
                    input=dict(prompt=r["messages"][1]["content"],text=json.dumps(r["messages"][2:-1],ensure_ascii=False)),
                    metadata=dict(board=r["board_id"],image_count=len(r["images"]),sample_id=r["id"])))
        progress["completed"]=len(outputs)+skipped
        if len(outputs)%10==0:
            print(split,progress["completed"],"/",progress["total"],flush=True)
        if cfg["phase"]=="smoke":
            break
    if not tokens:
        raise RuntimeError("No eligible evaluation rows")
    if len(outputs)+skipped!=cfg["panels"][split]:
        raise RuntimeError("Wrong evaluation population")
    result=dict(loss=loss/tokens,tokens=tokens,examples=len(outputs),excluded=skipped,
                failures={k:len(v) for k,v in cases.items()},distinct_outputs=len({o["actual"] for o in outputs}))
    save(evidence/(split+".json"),dict(summary=result,outputs=outputs))
    for rule,failures in cases.items():
        logger.store.record_validation_failures(logger.run_id,dict(schema_version=1,id=split+"-"+rule,
            rule_id=rule,split=split,stage=cfg["phase"],step=step,epoch=1,protocol="kicad-greedy-v1",
            checkpoint="adapter",checkpoint_sha256=weights,sampling="All failures on the fixed panel",
            count_unit="conversations",provenance="Verified Parquet rows, ordered by immutable release",
            evaluated_count=len(outputs),failed_count=len(failures),capture="complete",failures=failures))
    logger.log(step,{split+".loss":result["loss"]},stage=cfg["phase"]+"-"+split)
    print(split,result,flush=True)
    return result


def run(store,rec,root,plan,parent):
    from monitor import RunLogger
    from agent_creation import verify_seed,asset_parent
    from package_validation import validate_workspace
    import qwen_seed
    import importlib.metadata as metadata
    rid=rec["id"]
    cfg=rec["config"]
    folder=Path(cfg["output_dir"])
    central=store.root/"runs"/rid
    tools={t["function"]["name"]:t for t in read(root/"kipilot/tools.json")}
    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        raise RuntimeError("A BF16-capable CUDA training host is required")
    if any(metadata.version(k)!=v for k,v in read(store.root/"seeds/qwen3.5-9b.json")["packages"].items()):
        raise ValueError("Qwen environment changed. Check the host seed receipt.")
    proc=load_processor(qwen_seed.SEED)
    preview=next(selected(root,"train",dict(cfg,phase="smoke")))
    encode(proc,tools,preview)
    contract=rec["agent_request_sha256"]
    recover=rec["status"]=="paused"
    if recover:
        verify_seed(store,store.run_detail(rid)["model"])
        if folder!=asset_parent(store,rec["required_bytes"])/rec["serial"] or validate_workspace(store,rid)["issues"]:
            raise RuntimeError("Invalid workspace for recovery")
        if not (folder/"recovery.json").exists():
            raise RuntimeError("Missing recovery checkpoint")
        store.update_run(rid,dict(status="starting",heartbeat_unix=time.time()),recovery=True)
        logger=RunLogger.__new__(RunLogger)
        logger.run_id,logger.store=rid,store
    else:
        logger=RunLogger.start_queued(rid,store)
    progress=dict(phase="loading",step=0,completed=0,total=cfg["train_rows"])
    done=threading.Event()
    def beat():
        while not done.wait(25):
            try:
                logger.heartbeat(cfg["phase"],**progress.copy())
                print("[trainer heartbeat]",progress,flush=True)
            except Exception as err:
                print("Heartbeat error",err,flush=True)
    thread=threading.Thread(target=beat,daemon=True)
    thread.start()
    try:
        logger.heartbeat(cfg["phase"],**progress)
        evidence=central/"evidence"
        evidence.mkdir(exist_ok=True)
        shutil.copyfile(root/"SHA256SUMS",evidence/"dataset-SHA256SUMS.txt")
        save(evidence/"training.json",dict(python=sys.version,argv=sys.argv,cwd=os.getcwd(),
            gpu=torch.cuda.get_device_name(),cuda=torch.version.cuda,plan=plan,settings=cfg,
            versions={p:metadata.version(p) for p in ["torch","peft","transformers","pyarrow","pillow","bitsandbytes"]},
            parent_sha256=digest(parent/"adapter_model.safetensors") if parent else None))
        random.seed(cfg["seed"])
        torch.manual_seed(cfg["seed"])
        print("Loading pinned Qwen weights",flush=True)
        model,_=qwen_seed.load_for_tuning()
        if parent:
            restore(model,load_file(parent/"adapter_model.safetensors"))
        progress["phase"]="training"
        state=train(model,proc,tools,root,cfg,logger,progress,folder,central/"STOP-KICAD",contract,recover)
        if not state:
            return 2
        progress.update(phase="saving",completed_epochs=1)
        adapter=folder/"adapter"
        model.save_pretrained(adapter,safe_serialization=True)
        weights=digest(adapter/"adapter_model.safetensors")
        restore(model,load_file(adapter/"adapter_model.safetensors"))
        scores={}
        for split in (["validation","test"] if cfg["phase"]=="refiner" else ["validation"]):
            scores[split]=evaluate(model,proc,tools,root,cfg,logger,progress,split,weights,state["step"],evidence)
        logger.finish(weights_sha256=weights,scores=scores,training=state,quality="Pending independent review")
        print("Completed",rid,adapter,flush=True)
        return 0
    except BaseException as err:
        logger.finish("failed",error=str(err)[:1000])
        raise
    finally:
        done.set()
        thread.join(timeout=5)
