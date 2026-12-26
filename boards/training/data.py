"""Content-pinned data selection shared by registration and both launchers."""
import hashlib
from io import BytesIO
import json
from pathlib import Path
import random

FOCUS = {"wire_bend", "route_bend", "via_gap", "route_gap", "masked_assignment",
         "compare_renamed", "compare_extra_pads", "compare_unassigned", "compare_multiple_pcb_nets"}
SPLITS = ("train","validation","test")


def digest(file):
    with Path(file).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def save(path,obj):
    tmp=path.with_suffix(".writing")
    tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf8")
    tmp.replace(path)


def release(root,sha):
    matches=[d for d in root.iterdir() if d.is_dir() and not d.name.startswith(".")
             and (d/"SHA256SUMS").is_file() and digest(d/"SHA256SUMS")==sha]
    if len(matches)!=1:
        raise RuntimeError("Expected exactly one verified dataset directory next to the batch files")
    return matches[0]


def files(root):
    for line in (root/"SHA256SUMS").read_text("utf8").splitlines():
        sha,name=line.split("  ",1)
        if Path(name).is_absolute() or ".." in Path(name).parts or ":" in name:
            raise ValueError("Unsafe dataset filename")
        yield name,sha


def rows(root,split,seed=0,columns=None,basics=None):
    import pyarrow.parquet as pq
    paths=[root/n for n,_ in files(root) if n.startswith("data/") and Path(n).name.startswith(split+"-") and n.endswith(".parquet")]
    if basics is not None:
        paths=[p for p in paths if (p.parent.name in ("fundamentals","starter_workflows"))==basics]
    if not paths:
        raise RuntimeError("Missing split "+split)
    rng=random.Random(seed)
    if seed:
        rng.shuffle(paths)
    for p in paths:
        for b in pq.ParquetFile(p).iter_batches(batch_size=64, columns=columns):
            yield from b.to_pylist()


def workload(counts,phase):
    """Mix in one basics example per four coarse or nine focused examples."""
    basic=sum(n for task,n in counts.items() if task.startswith("basic_"))
    design=sum(n for task,n in counts.items() if not task.startswith("basic_")
               and (phase=="coarse" or (phase=="refiner" and task in FOCUS)))
    return design,basic if phase=="foundation" else min(basic,design//(9 if phase=="refiner" else 4))


def curriculum_rows(root,split,seed,config):
    phase=config["phase"]
    if not config.get("curriculum") or phase=="smoke":
        yield from rows(root,split,seed)
    elif phase=="foundation":
        yield from rows(root,split,seed,basics=True)
    elif split!="train":
        yield from rows(root,split,seed)
    else:
        # Sample across both short and multi-step practice files, regardless of shard order.
        streams=rows(root,split,seed,basics=True)
        rng=random.Random(seed+17)
        left=config["available_basics"]
        target=config["practice_rows"]
        def sample():
            remaining=target
            for i,r in enumerate(streams):
                if not remaining:
                    break
                if rng.randrange(left-i)<remaining:
                    remaining-=1
                    yield r
        practice=sample()
        count=0
        for r in rows(root,split,seed,basics=False):
            if phase=="refiner" and r["task"] not in config["focus"]:
                continue
            yield r
            count+=1
            if target and count%(9 if phase=="refiner" else 4)==0:
                yield next(practice)
                target-=1
        if target:
            raise ValueError("Incorrect curriculum counts")


def selected(root,split,config):
    """Interleave training with a bounded shuffle. Evaluation order depends only on the frozen release."""
    seed=config["seed"] if split=="train" else 0
    rng=random.Random(seed)
    buf=[]
    seen={}
    for r in curriculum_rows(root,split,seed,config):
        if r["split"]!=split:
            raise ValueError("Split mismatch")
        task=r["task"]
        if split!="train":
            if seen.get(task,0)<config["eval_per_task"]:
                seen[task]=seen.get(task,0)+1
                yield r
            continue
        if config["phase"]=="smoke":
            if task=="route_gap" and len(r["images"])==2:
                yield r
                return
            continue
        if config["phase"]=="refiner" and task not in config["focus"] and not config.get("curriculum"):
            continue
        if len(buf)<512:
            buf.append(r)
        else:
            i=rng.randrange(len(buf))
            yield buf[i]
            buf[i]=r
    rng.shuffle(buf)
    yield from buf


def encode(proc,tools,r):
    """Use the seed's own template. Supervise assistant bodies and stop tokens only."""
    import torch
    from PIL import Image
    msgs=[]
    for m in r["messages"]:
        msg=dict(role=m["role"],content=m["content"])
        if m["tool_calls"]:
            msg["tool_calls"]=[dict(type="function",function=dict(name=c["function"]["name"],
                arguments=json.loads(c["function"]["arguments"]))) for c in m["tool_calls"]]
        if "<|im_" in msg["content"] or "<|vision_" in msg["content"]:
            raise ValueError("Reserved template tokens in source data")
        msgs.append(msg)
    images=[Image.open(BytesIO(x["bytes"])).convert("RGB") for x in r["images"]]
    prompt=msgs[1]["content"]
    prefix="<image>\n"*len(images)
    if not prompt.startswith(prefix):
        raise ValueError("Image alignment")
    msgs[1]["content"]=[{"type":"image"} for x in images]+[dict(type="text",text=prompt[len(prefix):])]
    tok=proc.tokenizer
    text=tok.apply_chat_template(msgs,tools=[tools[n] for n in r["tool_names"]],
          tokenize=False,enable_thinking=False,add_generation_prompt=False)
    data=proc(text=[text],images=images or None,return_tensors="pt")
    ids=data["input_ids"][0]
    labels=torch.full_like(ids,-100)
    header=tok.encode("<|im_start|>assistant\n<think>\n\n</think>\n\n",add_special_tokens=False)
    end=tok.convert_tokens_to_ids("<|im_end|>")
    tokens=ids.tolist()
    spans=[]
    for i in (ids==header[0]).nonzero().flatten().tolist():
        if tokens[i:i+len(header)]!=header:
            continue
        a=i+len(header)
        b=tokens.index(end,a)+1
        labels[a:b]=ids[a:b]
        spans.append((a,b))
    if not spans or len(spans)!=sum(m["role"]=="assistant" for m in msgs):
        raise ValueError(f"Chat template did not align with assistant turns for {r['id']}")
    data["labels"]=labels[None]
    return data,spans[-1]
