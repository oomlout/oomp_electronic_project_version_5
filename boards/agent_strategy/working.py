"""Offline controller experiments. This code has no live MCP dispatcher."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json
import random

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
LOCAL=ROOT/"data_not_in_git"

# The operator or dispatcher chooses the phase using the workspace state.
# No action or tool names are read from a target row when constructing a menu.
PHASES={
    "catalog": "kct__list_files kct__oomp_parts kct__kipilot_lookup kicad_lib_get_symbol",
    "workspace": "kct__list_files kicad_list_open_documents kicad_create_document kicad_open_document kicad_sch_get_symbols kicad_close_document",
    "schematic": "kicad_lib_get_symbol kicad_sch_get_symbols kicad_sch_get_labels kicad_sch_get_netlist kicad_sch_create_items kicad_sch_place_symbol_from_library kicad_sch_update_items",
    "verify": "kicad_open_document kicad_sch_get_symbols kicad_sch_get_netlist kicad_sch_save kicad_close_document kct__check_board",
    "transfer": "kct__list_files kct__kipilot_lookup kct__assign_footprint kct__create_pcb_from_schematic kct__check_board",
    "board": "kicad_open_document kicad_get_footprints kicad_get_pads kicad_get_nets kicad_close_document kct__check_board",
    "parts": "oomp__get_component oomp__get_kicad_assets oomp__get_pinout oomp__verify_kicad oomp__search_components oomp__search_parameters oomp__compare_components oomp__where_used",
    "layout": "oomp_project__get_components oomp_project__get_net_route kicad_get_pads kicad_get_items_by_net kicad_create_track_segments kicad_create_via kicad_move_footprint kicad_rotate_footprint",
    "discovery": "oomp__catalog_summary oomp_project__catalog_summary oomp__get_component oomp_project__search_boards",
    "research": "oomp_project__get_board oomp_project__get_board_image oomp_project__get_components oomp_project__get_connections oomp_project__get_schematic_circuit oomp_project__compare_schematic_pcb oomp_project__get_routing oomp_project__get_net_route oomp_project__measure_route",
    "engineering": "oomp__get_component oomp__get_kicad_assets oomp__verify_kicad oomp__where_used oomp_project__get_board kicad_lib_get_symbol kicad_lib_get_footprint",
    "inspect_pcb": "kicad_get_pads kicad_get_items_by_net kicad_get_connected_items kicad_get_tracks kicad_get_vias kicad_find_footprints kicad_get_board_summary kicad_get_netclass_for_nets",
}
PRACTICAL={
    "select":"catalog","pinout":"catalog","blocked":"catalog","inspect":"workspace",
    "wire":"schematic","bridge":"schematic","place":"schematic","fixture":"schematic","value":"schematic",
    "save":"verify","no_retry":"verify","reopen":"verify","checks":"verify","transfer":"transfer","board":"board",
}
SUBSET={"placement":"layout","routing":"layout","pcb_reconstruction":"layout",
    "engineering_workflows":"engineering","mcp_discovery":"discovery","component_intelligence":"parts",
    "reference_research":"research","schematic_reconstruction":"schematic","schematic_understanding":"schematic",
    "pcb_understanding":"inspect_pcb","schematic_to_pcb":"inspect_pcb","design_review":"inspect_pcb"}


def menu(phase,available):
    names=[n if "__" in n else "kipilot__"+n for n in PHASES[phase].split()]
    return sorted(set(names)&set(available))


def phase_for(row):
    # Diagnostic upper bound given a correct high-level phase. Not an intent classifier.
    return PRACTICAL.get(row["task"]) if row["subset"]=="practical" else SUBSET.get(row["subset"])


def compact_tool(tool):
    # Retain all validation constraints and parameter descriptions. Keep full originals at dispatch.
    def strip_titles(schema):
        if isinstance(schema,list):
            return [strip_titles(s) for s in schema]
        if not isinstance(schema,dict):
            return schema
        return {k:({p:strip_titles(t) for p,t in v.items()} if k=="properties" else strip_titles(v))
                for k,v in schema.items() if k!="title"}
    f=tool["function"]
    return dict(tool,function=dict(f,parameters=strip_titles(f["parameters"]),
                description=(f.get("description") or "").strip().split("\n")[0][:160]))


def calls(row):
    return [c["function"]["name"] for m in row["messages"] for c in (m["tool_calls"] or [])]


def action_kind(m):
    if not m.get("tool_calls"):
        return "reply"
    args=json.loads(m["tool_calls"][0]["function"]["arguments"])
    return "preview" if args.get("dry_run") is True else "commit" if args.get("dry_run") is False else "other_call"


def summary(vals):
    vals=sorted(vals)
    if not vals:
        return {}
    return dict(n=len(vals),median=vals[(len(vals)-1)//2],p95=vals[int(.95*(len(vals)-1))],
                maximum=max(vals),fit4096=sum(v<=4096 for v in vals),reserve512=sum(v<=3584 for v in vals))


def find_sample():
    for root in sorted(LOCAL.glob("joint-check-*/release-joint-v3"),reverse=True):
        if (root/"COMPLETE.json").is_file() and json.loads((root/"COMPLETE.json").read_bytes())["build_mode"]=="sample":
            return root/"sft"
    raise FileNotFoundError("Pass --sft pointing at a joint sft folder")


def records(root):
    import pyarrow.parquet as pq
    for folder in sorted((root/"data").iterdir()):
        # All available train rows on small smoke shards, bounded prefix on larger snapshots.
        for file in sorted(folder.glob("train-*.parquet"))[:1]:
            for batch in pq.ParquetFile(file).iter_batches(batch_size=8):
                for row in batch.to_pylist():
                    if row["split"]!="train":
                        raise ValueError("Not a training example")
                    yield row


def audit(root,out):
    import torch
    from transformers import AutoProcessor
    from boards.training.data import encode
    torch.set_num_threads(1)
    processor=AutoProcessor.from_pretrained(str(LOCAL/"kicad-processor"),local_files_only=True)
    tok=processor.tokenizer
    raw={t["function"]["name"]:t for t in json.loads((root/"kipilot/tools.json").read_bytes())}
    small={k:compact_tool(v) for k,v in raw.items()}
    def measure(bank,r,names):
        batch,span=encode(processor,bank,dict(r,tool_names=names))
        labels=batch["labels"][0]
        return len(labels),int((labels!=-100).sum()),span[1]-span[0]
    result=[]
    blank=dict(id="control",messages=[dict(role=k,content=v,tool_calls=[]) for k,v in
               [("system","KiCad"),("user","Check"),("assistant","OK")]],images=[])
    overhead={}
    for mode,keys in [("all",list(raw)),*[(k,menu(k,raw)) for k in PHASES]]:
        overhead[mode]=dict(tools=len(keys),**{name:measure(b,blank,keys)[0]-measure(b,blank,[])[0]
                    for name,b in (("full",raw),("short",small))})
    print("Tool costs",overhead,flush=True)
    for i,r in enumerate(records(root)):
        actual=calls(r)
        keys=r["tool_names"]
        phase=phase_for(r)
        original,targets,last=measure(raw,r,keys)
        compact=measure(small,r,keys)[0]
        wide=measure(raw,r,list(raw))[0] if actual else None
        stage=menu(phase,raw) if phase else []
        missing=sorted(set(actual)-set(stage)) if phase else []
        staged=measure(small,r,stage)[0] if phase and actual else None
        if not set(actual)<=set(keys):
            raise ValueError("A required tool is missing from the original row")
        final=r["messages"][-1]
        result.append(dict(subset=r["subset"],task=r["task"],images=len(r["images"]),original=original,
            compact=compact,wide=wide,phase=phase,staged=staged,missing=missing,targets=targets,last=last,
            final=action_kind(final),menu=len(keys),actions=len(actual),
            exact=bool(actual) and set(keys)==set(actual),first=bool(actual) and keys[0]==actual[0],
            final_call=bool(actual) and bool(final.get("tool_calls")),
            supervised_turns=sum(m["role"]=="assistant" for m in r["messages"])))
        if i%50==0:
            print("Measured",i+1,flush=True)
    def stats(rr):
        call=[r for r in rr if r["actions"]]
        mapped=[r for r in call if r["phase"]]
        return dict(rows=len(rr),image_rows=sum(bool(r["images"]) for r in rr),tool_rows=len(call),
            first_menu_hit=sum(r["first"] for r in call),exact_menu=sum(r["exact"] for r in call),
            tool_rows_ending_text=sum(not r["final_call"] for r in call),
            assistant_turns=sum(r["supervised_turns"] for r in rr),last_over_256=sum(r["last"]>256 for r in rr),
            all_tokens=sum(r["original"] for r in rr),target_tokens=sum(r["targets"] for r in rr),
            last_tokens=sum(r["last"] for r in rr),original=summary([r["original"] for r in call]),
            short=summary([r["compact"] for r in call]),all_tools=summary([r["wide"] for r in call]),
            phase_mapped=len(mapped),phase_capable=sum(not r["missing"] for r in mapped),
            phase_fit=sum(not r["missing"] and r["staged"]<=4096 for r in mapped),
            missed_tools=Counter(k for r in mapped for k in r["missing"]),
            staged=summary([r["staged"] for r in mapped if not r["missing"]]))
    data=dict(menu_cost=overhead,total=stats(result),subsets={k:stats([r for r in result if r["subset"]==k])
         for k in sorted({r["subset"] for r in result})},sample_sha256=sha256((root/"SHA256SUMS").read_bytes()).hexdigest(),
         processor_sha256=sha256((LOCAL/"kicad-processor/tokenizer.json").read_bytes()).hexdigest())
    out.mkdir(exist_ok=True,parents=True)
    (out/"audit.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf8")
    (out/"lengths.json").write_text(json.dumps(result,indent=1)+"\n",encoding="utf8")
    print(json.dumps(data["total"]),flush=True)


if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sft",type=Path)
    ap.add_argument("--out",type=Path,default=HERE/"results")
    opts=ap.parse_args()
    audit(opts.sft or find_sample(),opts.out)
