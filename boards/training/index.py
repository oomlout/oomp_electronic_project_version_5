"""Make a compact, board-level Observatory catalog. The full training input stays on disk."""
from collections import Counter,defaultdict
from pathlib import Path
from io import BytesIO
import base64
import hashlib
import json
import sys
import pyarrow.parquet as pq
if __package__:
    from .data import FOCUS, SPLITS, digest, files, read, save
else:
    from data import FOCUS, SPLITS, digest, files, read, save


def catalog(root):
    sha=digest(root/"SHA256SUMS")
    board={r["board_id"]:r for line in (root/"provenance/boards.jsonl").read_text("utf8").splitlines()
           if (r:=json.loads(line))}
    counts={s:Counter() for s in SPLITS}
    per_board=defaultdict(Counter)
    sample={}
    ids=defaultdict(hashlib.sha256)
    pics=set()
    practice_samples=Counter()
    n=0
    for name,expected in files(root):
        raw=(root/name).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=expected:
            raise ValueError(name)
        if not name.endswith(".parquet"):
            continue
        for batch in pq.ParquetFile(BytesIO(raw)).iter_batches(batch_size=96):
            for r in batch.to_pylist():
                b=r["board_id"]
                split=r["split"]
                assert board[b]["split"]==split
                counts[split][r["task"]]+=1
                practice=r["task"].startswith("basic_")
                if practice and b not in sample:
                    if practice_samples[split]>=24:
                        continue
                    practice_samples[split]+=1
                per_board[b][r["task"]]+=1
                ids[b].update(r["id"].encode())
                key=(r["subset"],split)
                use_pic=key not in pics and r["images"] and not sample.get(b,{}).get("media")
                if b not in sample or use_pic:
                    media=[]
                    if use_pic:
                        pics.add(key)
                        for image in r["images"]:
                            blob=image["bytes"]
                            media.append(dict(base64=base64.b64encode(blob).decode(),sha256=hashlib.sha256(blob).hexdigest()))
                    last=r["messages"][-1]
                    sample[b]=dict(id=r["id"],title=b.removeprefix("oomp_project_github_")[:128],
                         split=split,source="KiCad practice" if practice else "OOMP",phase=r["subset"],label=r["task"],
                         system=r["messages"][0]["content"],prompt=r["messages"][1]["content"],
                         text=last["content"] or json.dumps(last["tool_calls"][0]["function"],ensure_ascii=False),
                         metadata=dict(board=b,group_id=r["family"],repository=board[b]["repository"]),media=media)
        n+=1
        if n%20==0:
            print(n,"shards read",flush=True)
    totals={s:sum(v.values()) for s,v in counts.items()}
    if sum(totals.values())!=read(root/"provenance/build.json")["examples"]:
        raise ValueError("Count mismatch")
    for b,s in sample.items():
        s["metadata"].update(task_counts=per_board[b],example_ids_sha256=ids[b].hexdigest())
    desc=dict(schema_version=1,id="oomp-kicad-"+sha[:16],name="KiCad schematics, boards and KiPilot control",
         version=sha,modality="multimodal",description="Static training conversations derived from paired OOMP schematics and PCB designs. Explore shows one representative prompt and final target per board, with selected PNG previews. The trainer reads all eligible rows from verified Parquet.",
         learning_goal="Inspect circuits, follow signal assignments across domains and propose KiPilot dry runs.",
         composition=f"{len(board)} grouped board records, seven task subsets, optional real schematic crops and schematic or copper drawings.",
         sample_unit="A conversation for training. A board with one example and per-task counts for browsing.",
         counts=totals,count_unit="Conversations before token budget filtering. Each image belongs to its conversation.",
         preprocessing="Qwen chat template and vision processor. Mask everything except assistant responses. Discard over-budget sequences intact and report exclusions.",
         label_provenance="Programmatic reconstructions and tool observations from saved CAD, with KiPilot 0.4.0 schemas. No claim of electrical validity.",
         source="OOMP KiCad release SHA256SUMS "+sha,split_policy="Group by shared repository and source hashes before removing duplicate pairs.",
         evaluation="Frozen validation panels, with held-out test reserved for the final adapter.",
         license="Mixed upstream rights. Review before redistribution.",
         limitations=["Synthetic filtered tool outputs. No live KiCad edits.","Multiple geometries can be correct."],
         fingerprint=sha)
    if practice_samples:
        desc.update(name="KiCad fundamentals and OOMP design repair",
             description="Static KiPilot exercises and OOMP schematic and board designs. Browse one prompt per design and a sample of practice projects.",
             learning_goal="Create projects, inspect and edit disposable circuits, preview changes to existing boards and verify outcomes.",
             composition=f"{len(board)} groups, nine subsets, sheet crops, diagrams and tool conversations.",
             split_policy="Group related designs by source. Keep every exercise from one practice project together.",
             label_provenance="Filtered KiPilot recordings, authored questions, parameterized exercises and saved CAD reconstructions.",
             limitations=["Familiar templates occur in held-out projects.","The trainer never executes tools or checks physical validity."])
    return dict(description=desc,examples=list(sample.values())),counts


if __name__=="__main__":
    root,out=map(Path,sys.argv[1:])
    package,counts=catalog(root)
    save(out/"catalog.json",package)
    save(out/"counts.json",counts)
    print(package["description"]["counts"],len(package["examples"]),sum(counts["train"][k] for k in FOCUS))
