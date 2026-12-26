"""Scan training annotations only. Do not load images or held-out content."""
from collections import Counter,defaultdict
import argparse,json
from pathlib import Path
import pyarrow.parquet as pq
from .working import LOCAL,HERE,calls
from .menus import deployed

def inspect(root):
    permitted={k.removeprefix("kipilot__") for k in deployed()}
    stats=defaultdict(Counter)
    placement=Counter()
    tools=Counter()
    missing=Counter()
    callfield="messages.list.element.tool_calls.list.element.function."
    columns=["split","subset","tool_names","messages.list.element.role",callfield+"name",callfield+"arguments"]
    files=sorted((root/"data").glob("*/train-*.parquet"))
    if not files:
        raise FileNotFoundError("No training shards found")
    for i,p in enumerate(files):
        with pq.ParquetFile(p) as shard:
            for b in shard.iter_batches(columns=columns,batch_size=64,use_threads=False):
                for r in b.to_pylist():
                    if r["split"]!="train":
                        raise ValueError("Unexpected split")
                    seq=calls(r)
                    names=r["tool_names"]
                    st=stats[r["subset"]]
                    st["rows"]+=1
                    st["turns"]+=sum(m["role"]=="assistant" for m in r["messages"])
                    if not seq:
                        continue
                    st["with_tools"]+=1
                    st["calls"]+=len(seq)
                    st["first_hit"]+=int(names[0]==seq[0])
                    st["exact_menu"]+=int(set(names)==set(seq))
                    st["last_is_text"]+=int(not r["messages"][-1]["tool_calls"])
                    unscoped={n for n in seq if n.removeprefix("kipilot__") not in permitted}
                    st["outside_scoped_ki"]+=int(bool(unscoped))
                    missing.update(unscoped)
                    tools.update(seq)
                    for msg in r["messages"]:
                        for call in msg["tool_calls"] or []:
                            fn=call["function"]
                            if fn["name"].endswith("sch_place_symbol_from_library"):
                                arg=json.loads(fn["arguments"])
                                kind={True:"preview",False:"commit"}.get(arg.get("dry_run"),"unspecified")
                                placement[kind+" "+arg.get("lib_id","unknown")]+=1
        if (i+1)%50==0:
            print("Read training annotations from",i+1,"files",flush=True)
    total=sum(stats.values(),Counter())
    return dict(shards=len(files),total=total,subsets=stats,placements=placement,calls=tools,unsupported_rows=missing)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--foundation",type=Path,default=LOCAL/"huggingface/oomp-kicad-curriculum")
    ap.add_argument("--out",type=Path,default=HERE/"results")
    args=ap.parse_args()
    data=inspect(args.foundation)
    print(data["total"],data["placements"].most_common(8))
    args.out.mkdir(exist_ok=True,parents=True)
    (args.out/"foundation.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf8")
