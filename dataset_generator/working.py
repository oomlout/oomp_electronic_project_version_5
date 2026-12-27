"""Build one immutable, local release. There is no network or editor client here."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime,timezone
from itertools import islice
from pathlib import Path
import tempfile

import pymupdf
from boards.dataset.working import Board,inventory
from mcp_server.storage.working import ROOT
from . import schematic,pcb
from .package import Shards,publish_files,sha,SPLITS
from .protocol import HERE
from .verify import verify,geometry


def one_board(args):
    meta,cap=args
    b=Board(meta)
    rows=[]
    with pymupdf.open(stream=b.pdf,filetype="pdf") as pdf:
        for mod in (schematic,pcb):
            for r in mod.exercises(b,pdf,cap):
                geometry(r)
                rows.append(r)
    return b.meta,rows


def generate(work,jobs):
    if jobs==1:
        yield from map(one_board,work)
        return
    # Keep the number of rendered but unwritten boards bounded.
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        it=iter(work)
        while chunk:=list(islice(it,2*jobs)):
            yield from pool.map(one_board,chunk)


def select(rows,limit):
    if not limit:
        return rows
    first=[next(r for r in rows if r["split"]==s) for s in SPLITS if any(r["split"]==s for r in rows)]
    return (first+[r for r in rows if r not in first])[:limit]


def build(output,limit=0,cap=18,jobs=2):
    print("Reading OOMP manifests and grouping related projects...",flush=True)
    rows,excluded=inventory()
    if not rows:
        raise RuntimeError("No paired OOMP assets found. Check report/mcp_schematics.md.")
    chosen=select(rows,limit)
    next(r for r in chosen if r["split"]=="train")["intro"]=True
    print(f"{len(chosen)} of {len(rows)} unique source pairs selected.",flush=True)
    output=Path(output).resolve()
    if output.is_relative_to(ROOT) and not output.is_relative_to(ROOT/"data_not_in_git"):
        raise ValueError("Use data_not_in_git for temporary builds inside this checkout")
    output.mkdir(parents=True,exist_ok=True)
    stage=Path(tempfile.mkdtemp(prefix=".building-",dir=output))
    print(f"Staging at {stage}",flush=True)
    writer=Shards(stage)
    metadata=[]
    work=[(r,cap) for r in chosen]
    for i,(meta,examples) in enumerate(generate(work,jobs),1):
        for r in examples:
            writer.add(r)
        metadata.append(meta)
        if i%5==0 or i==1 or i==len(work):
            print(f"[{i}/{len(work)}] {len(writer.ids):,} examples and {writer.images:,} images",flush=True)
    stats=writer.finish()
    if not stats["examples"]:
        raise ValueError("No eligible tasks")
    stats.update(boards=len(chosen),cap=cap,limit=limit,eligible=len(rows),format_version=1,
                 kipilot_version="0.4.0",seed="source SHA-256",source_exclusions=len(excluded),
                 generator={p.name:sha(p) for p in sorted(HERE.glob("*.py"))},
                 board_adapter_sha256=sha(ROOT/"boards/dataset/working.py"))
    publish_files(stage,stats,writer.sample,metadata,excluded)
    print("Reopening shards and checking images, tool calls, geometry and checksums...",flush=True)
    verify(stage)
    stamp=datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    prefix="sample" if limit else "release"
    final=output/f"oomp-kicad-{prefix}-{stamp}-{sha(stage/'SHA256SUMS')[:10]}"
    if final.exists():
        raise FileExistsError(final)
    stage.rename(final)
    print(f"Verified {stats['examples']:,} examples. Open {final/'README.md'}",flush=True)
    return final


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output",type=Path,default=Path(r"E:\kicad_training"))
    cli.add_argument("--limit",type=int,default=0,help="Maximum boards for a sample. Zero selects all.")
    cli.add_argument("--cap",type=int,default=18,help="Per-board target cap for each main task family.")
    cli.add_argument("--jobs",type=int,default=2)
    cli.add_argument("--verify",type=Path,help="Only verify a previously built directory")
    a=cli.parse_args()
    if a.verify:
        print("Verified",verify(a.verify)["examples"],"examples")
    else:
        if a.limit<0 or a.cap<1 or not 1<=a.jobs<=16:
            cli.error("Use nonnegative limit, positive cap and 1 to 16 jobs")
        build(a.output,a.limit,a.cap,a.jobs)


if __name__=="__main__":
    main()
