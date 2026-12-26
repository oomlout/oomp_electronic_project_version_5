"""CLI entry point for an offline KiCad + OOMP dataset build."""
import argparse
from collections import Counter
from datetime import datetime,timezone
import json
from pathlib import Path
import os
from threading import Thread, Event
import time

from dataset_generator.kicad_with_oomp.evidence import Evidence,PART,BOARD,URLS,NoRecord,key
from dataset_generator.kicad_with_oomp.dialogue import conversation,step,pick
from dataset_generator.kicad_with_oomp.parts import identity,component,parts,summary,SAMPLE_IDS,IDENTITY
from dataset_generator.kicad_with_oomp.research import board_examples
from dataset_generator.kicad_with_oomp.layout import placement,routing
from dataset_generator.kicad_with_oomp.release import Publication,manifest,checked,PIN
from dataset_generator.package import sha,write_json,SPLITS

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/"data_not_in_git/huggingface/oomp-kicad-curriculum"
SHARE=Path("E:/kicad_training/huggingface/oomp-kicad-curriculum")


def selected_parts(e,sample):
    if sample:
        ids=list(SAMPLE_IDS)
        need={"validation","test"}
        for row in e.get(PART,"search_components",limit=50,offset=0)["items"]:
            part,_=component(e,row["id"])
            if part and identity(part)["split"] in need:
                need.remove(identity(part)["split"])
                ids.append(row["id"])
            if not need:
                break
        return ids
    entries=[row["id"] for _,page in e.pages(PART,"search_components") for row in page["items"]]
    if len(set(entries))!=len(entries) or len(entries)!=e.get(PART,"catalog_summary")["components"]:
        raise ValueError("The component index changed during pagination. Start a fresh cache.")
    return sorted(entries)


def sample_boards(known):
    preferred=next(v for k,v in known.items() if "github_sparkfun_adxl345_breakout_" in k)
    return [preferred]+[next(v for v in known.values() if v["split"]==split and v["scope"]=="project"
                            and v["board_id"]!=preferred["board_id"]) for split in SPLITS]


def generate(e,publication,known,options,state):
    report=Counter()
    catalogue=[]
    for row in summary(e):
        publication.add(row)
    ids=selected_parts(e,options.sample)
    if options.part_limit:
        ids=ids[:options.part_limit]
    state["phase"]="component evidence"
    print("Collecting",len(ids),"part identifiers",flush=True)
    for i,code in enumerate(ids,1):
        state["progress"]=f"{i}/{len(ids)}"
        try:
            part,lookup=component(e,code)
            if not part:
                if lookup[2].get("status")=="ambiguous":
                    meta=dict(board_id="ambiguous-"+key(code)[:12],family="kw-catalog",split="train")
                    publication.add(conversation(meta,"mcp_discovery","ambiguous_catalogue_id",
                        f"Resolve catalogue code {code} before selecting a part. Is it unique?",[lookup],
                        f"The catalogue returned {lookup[2]['total']} candidates. Confirm the exact manufacturer part number or canonical ID."))
                report["unresolved_identifier"]+=1
                continue
            meta=identity(part)
            catalogue.append(dict(**meta,source=part.get("source"),name=part.get("name")))
            for row in parts(e,meta,part):
                publication.add(row)
            alias=part.get("part_number_lcsc") or part.get("short_code")
            if isinstance(alias,str) and alias.strip() and len(alias)<120:
                q=dict(query=alias,limit=5)
                result=e.get(PART,"search_components",**q)
                hit=next((x for x in result["items"] if x["id"]==part["id"]),None)
                if hit:
                    visible=step(PART,"search_components",q,dict(items=[pick(hit,*IDENTITY)],total=result["total"]))
                    publication.add(conversation(meta,"mcp_discovery","search_by_alias",
                        f"Search OOMP for {alias}. Give the ID and category of one matching catalogue record.",
                        [visible],f"{hit['id']} ({hit.get('category','unknown')})."))
        except NoRecord:
            report["component_tool_error"]+=1
        if i%100==0:
            print("Components",state["progress"],"new rows",len(publication.shards.ids),flush=True)
    state["phase"]="reference boards and geometry"
    boards=sample_boards(known) if options.sample else list(known.values())
    if options.board_limit:
        boards=boards[:options.board_limit]
    print("Reading",len(boards),"reference designs",flush=True)
    for idx,meta in enumerate(boards,1):
        state["progress"]=f"{idx}/{len(boards)}"
        places,routes=[],[]
        try:
            for r in board_examples(e,meta,known,options,report,places,routes):
                publication.add(r)
        except NoRecord as fault:
            report["board_tool_error"]+=1
            if report["board_tool_error"]<=5:
                print("Unavailable reference evidence:",str(fault)[:190],flush=True)
        for specs,fn,name in ((places,placement,"placement"),(routes,routing,"routing")):
            if not specs:
                report["no_"+name+"_seed"]+=1
                continue
            for i in range(options.layouts):
                spec,obs=specs[i%len(specs)]
                result=fn(meta,spec,i,[obs] if i%3==0 else ())
                if result:
                    example,pair=result
                    publication.add(example,pair if i%5 in (0,2) else None)
                else:
                    report["ambiguous_geometry"]+=1
        if idx%10==0 or options.sample:
            print("Boards",state["progress"],"new SFT",len(publication.shards.ids),
                  "preference pairs",sum(publication.tasks.values()),flush=True)
    if not options.small and (len(catalogue)<len(ids)*.9 or report["stale_pcb"]+report["board_tool_error"]>len(boards)*.1):
        raise ValueError("Too much catalogue or board evidence was unavailable. Inspect the sources and rebuild with a fresh snapshot.")
    print("Coverage exceptions",dict(report),flush=True)
    return catalogue,report


def run(options):
    files=manifest(options.base)
    checked(options.base,files,"kipilot/tools.json")
    board_path=checked(options.base,files,"provenance/boards.jsonl")
    known={row["board_id"]:row for row in map(json.loads,board_path.read_bytes().splitlines())}
    if len(known)!=910:
        raise ValueError("Reference group manifest changed")
    opts={k:getattr(options,k) for k in ("sample","part_limit","board_limit","parts_per_board","nets_per_board","layouts","images")}
    signature=key([PIN,opts,options.parts_url,options.project_url])[:14]
    cache_dir=Path(os.getenv("OOMP_DATASET_CACHE",ROOT/"data_not_in_git/kicad_with_oomp"))
    cache=options.offline or options.cache or (cache_dir/(signature+".sqlite"))
    mode="sample" if options.small else "release"
    root=options.output.resolve()
    root.mkdir(parents=True,exist_ok=True)
    stamp=datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    dest=root/f"{mode}-{stamp}"
    scratch=dest.with_name("building-"+dest.name)
    scratch.mkdir()
    started=time.monotonic()
    stop=Event()
    state=dict(phase="Reading MCP schemas",progress="")
    print("Building",scratch,"\nInput",options.base,"\nEvidence cache",cache,flush=True)
    with Evidence(cache,offline=bool(options.offline),urls={PART:options.parts_url,BOARD:options.project_url}) as e:
        def heartbeat():
            while not stop.wait(30):
                print(f"[{time.strftime('%H:%M:%S')}] {state['phase']} {state['progress']} | "
                      f"{e.calls:,} captured, {e.hits:,} reused | {int(time.monotonic()-started)}s elapsed",flush=True)
        Thread(target=heartbeat,daemon=True).start()
        try:
            bank=e.tools(options.base)
            publication=Publication(scratch,options.base,bank,e.validators,options.small)
            catalogue,report=generate(e,publication,known,options,state)
            state.update(phase="Converting the original KiCad curriculum",progress="")
            publication.keep_base()
            state.update(phase="Verifying and packaging both datasets",progress="")
            e.db.commit()
            receipt=dict(input_sha256=PIN,build_mode=mode,settings=opts,coverage=dict(report),
                tools=len(bank),component_index=e.get(PART,"catalog_summary")["components"],
                board_index=e.get(BOARD,"catalog_summary")["boards"],format_version=1)
            stats,prefs=publication.finish(receipt,catalogue)
            private=scratch/"private"
            private.mkdir()
            # A SQLite backup includes committed pages even if another reader is present.
            import sqlite3
            copy=sqlite3.connect(private/"evidence.sqlite")
            try:
                e.db.backup(copy)
            finally:
                copy.close()
            write_json(scratch/"COMPLETE.json",dict(**receipt,completed=datetime.now(timezone.utc).isoformat(),
                conversations=stats["examples"],pairs=prefs["examples"],
                manifest_sha256={n:sha(scratch/n/"SHA256SUMS") for n in ("sft","preferences")},
                evidence_sha256=sha(private/"evidence.sqlite")))
        finally:
            stop.set()
    scratch.rename(dest)
    print("Completed:",dest,"\nKeep private/ out of uploads. No training or publishing was started.",flush=True)
    return dest


def parser():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,default=Path("E:/kicad_with_oomp"))
    ap.add_argument("--base",type=Path,default=BASE if (BASE/"SHA256SUMS").exists() else SHARE)
    ap.add_argument("--sample",action="store_true",help="Small end-to-end release with real observations")
    mode=ap.add_mutually_exclusive_group()
    mode.add_argument("--offline",type=Path,help="Replay a complete evidence.sqlite without network access")
    mode.add_argument("--cache",type=Path,help="New or resumable local evidence cache")
    ap.add_argument("--parts-url",default=URLS[PART])
    ap.add_argument("--project-url",default=URLS[BOARD])
    ap.add_argument("--part-limit",type=int)
    ap.add_argument("--board-limit",type=int)
    ap.add_argument("--parts-per-board",type=int,default=8)
    ap.add_argument("--nets-per-board",type=int,default=8)
    ap.add_argument("--layouts",type=int,help="Placement and routing proposals per eligible board, per type")
    ap.add_argument("--no-images",dest="images",action="store_false",help="Skip live project image requests")
    return ap


def main():
    ap=parser()
    options=ap.parse_args()
    options.small=bool(options.sample or options.part_limit or options.board_limit)
    if options.layouts is None:
        options.layouts=10 if options.small else 84
    if any(x is not None and x<1 for x in [options.part_limit,options.board_limit,options.layouts,options.nets_per_board,options.parts_per_board]):
        ap.error("All limits must be positive")
    run(options)


if __name__=="__main__":
    main()
