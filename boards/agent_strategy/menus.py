"""Offline leave-one-family-out retrieval and dispatch feasibility, never agent accuracy."""
from collections import Counter,defaultdict
from math import log,sqrt
import argparse,ast,json,re
from .working import HERE,LOCAL,Path,find_sample,records,calls

def deployed():
    # Read literal capability declarations from the exact frozen harness adapter.
    adapter=LOCAL/"practical-adapter/benchmark_tools/kipilot_session.py"
    declared={}
    for node in ast.parse(adapter.read_text("utf8")).body:
        if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
            key=node.targets[0].id
            if key=="DOCUMENTS":
                declared[key]=ast.literal_eval(node.value)
            if key=="TOOLS":
                declared[key]=declared["DOCUMENTS"]|ast.literal_eval(node.value.right)
    return {"kipilot__"+n for n in declared["TOOLS"]}


def features(row,prior):
    # Only the visible request, previous tool names, and the presence of images.
    # Never inspect tool_names, task, subset, output arguments or future observations.
    words=re.findall("[a-z]{3,}",row["messages"][1]["content"].lower())
    freq=Counter(w for w in words if w not in ("the","with","and","that","this","for","from","use"))
    freq["last:"+(prior[-1] if prior else "START")]=3
    freq["step:"+str(min(len(prior),4))]=1
    if row["images"]:
        freq["image"]=1
    return freq


def evaluate(root,holdout="family"):
    bank=json.loads((root/"kipilot/tools.json").read_bytes())
    names={t["function"]["name"] for t in bank}
    scoped={n for n in names if n.startswith("kct__")} | (deployed()&names)
    rows=[]
    trials=[]
    for row in records(root):
        truth=calls(row)
        if not truth:
            continue
        rowid=len(rows)
        rows.append((truth,row[holdout],row["subset"]))
        for j,t in enumerate(truth):
            trials.append((rowid,t,features(row,truth[:j])))
    fam=Counter(f for _,f,_ in rows)
    df=Counter(x for _,_,ft in trials for x in ft)
    vocab={k:1+log((1+len(trials))/(1+n)) for k,n in df.items()}
    def normalize(ft):
        w={x:n*vocab[x] for x,n in ft.items()}
        norm=sqrt(sum(a*a for a in w.values()))
        return {k:v/norm for k,v in w.items()}
    # Unlabelled local vocabulary shared for speed. No targets from query family in ranker.
    index=defaultdict(list)
    pop=Counter()
    family_counts=defaultdict(Counter)
    for i,(rid,t,ft) in enumerate(trials):
        pop[t]+=1
        family_counts[rows[rid][1]][t]+=1
        for k,v in normalize(ft).items():
            index[k].append((i,v))
    a={}
    for rid,t,ft in trials:
        family=rows[rid][1]
        scores=Counter()
        for k,v in normalize(ft).items():
            for j,other in index[k]:
                if rows[trials[j][0]][1]!=family:
                    scores[j]+=v*other
        nearest=Counter()
        for j,v in scores.most_common(16):
            nearest[trials[j][1]]+=v*v
        for method,weights in (("popularity",pop-family_counts[family]),("neighbor",nearest)):
            ranked=sorted(names,key=lambda name:(-weights[name],-(pop[name]-family_counts[family][name]),name))
            for k in (3,5,8,12):
                state=a.setdefault(f"{method}_{k}",dict(hits=0,missed=set(),errors=Counter()))
                if t in ranked[:k]:
                    state["hits"]+=1
                else:
                    state["missed"].add(rid)
                    state["errors"][rows[rid][2]]+=1
    retrieval={key:dict(next_calls=d["hits"],whole_traces=len(rows)-len(d["missed"]),
                       missed_by_subset=d["errors"]) for key,d in a.items()}
    feasible={}
    for key,tools in [("recorded_union",names),("scoped",scoped),("kipilot_only",deployed()&names)]:
        reachable=sum(set(seq)<=tools for seq,_,_ in rows)
        feasible[key]=dict(menu_union=len(tools),whole_traces=reachable,
            callable=sum(t in tools for _,t,_ in trials),
            missing=Counter(t for _,t,_ in trials if t not in tools))
    return dict(tool_rows=len(rows),calls=len(trials),groups=len(fam),held_out=holdout,
                retrieval=retrieval,native_names=feasible,scoped_names=sorted(scoped))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--sft",type=Path)
    parser.add_argument("--out",type=Path,default=HERE/"results")
    opts=parser.parse_args()
    root=opts.sft or find_sample()
    results=evaluate(root)
    results["unseen_task"]=evaluate(root,"task")
    opts.out.mkdir(exist_ok=True,parents=True)
    (opts.out/"menus.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf8")
    for report in (results,results["unseen_task"]):
        print(report["held_out"],report["groups"],report["retrieval"]["neighbor_5"])
    for name,info in results["native_names"].items():
        print(name,info["menu_union"],info["whole_traces"],info["callable"])
