"""Teacher-forced next-action scoring. Predictions are data, never executable."""
import argparse
import base64
from collections import Counter
import json
from pathlib import Path

from boards.training.data import rows, read
from dataset_generator.protocol import compact


def cases(root,split,limit=5):
    tools={t["function"]["name"]:t for t in read(root/"kipilot/tools.json")}
    seen=Counter()
    for row in rows(root,split):
        if not row["task"].startswith("basic_") or seen[row["task"]]>=limit:
            continue
        seen[row["task"]]+=1
        for i,msg in enumerate(row["messages"]):
            if not msg["tool_calls"]:
                continue
            fn,=msg["tool_calls"]
            target=fn["function"]
            key=row["id"]+"-"+str(i)
            yield (dict(id=key,messages=row["messages"][:i],tools=[tools[n] for n in row["tool_names"]],
                        images_png_base64=[base64.b64encode(im["bytes"]).decode() for im in row["images"]]),
                   dict(id=key,name=target["name"],arguments=json.loads(target["arguments"])))


def score(expected,predictions):
    found={}
    for item in predictions:
        if item["id"] in found:
            raise ValueError("Duplicate prediction")
        found[item["id"]]=item
    metrics=Counter()
    for gold in expected:
        pred=found.pop(gold["id"],{})
        metrics["actions"]+=1
        metrics["missing"]+=not pred
        name=pred.get("name")==gold["name"]
        metrics["tool_correct"]+=name
        args=pred.get("arguments")
        metrics["exact"]+=name and compact(args)==compact(gold["arguments"])
        if isinstance(args,dict) and gold["arguments"].get("dry_run") is True and args.get("dry_run") is not True:
            metrics["lost_preview"]+=1
    if found:
        raise ValueError("Unknown prediction ID")
    return dict(metrics)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("root",type=Path)
    parser.add_argument("--split",choices=["validation","test"],default="validation")
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--export",type=Path)
    mode.add_argument("--score",type=Path)
    opts=parser.parse_args()
    pairs=cases(opts.root,opts.split)
    if opts.export:
        with opts.export.open("x",encoding="utf8") as f:
            for case,_ in pairs:
                f.write(compact(case)+"\n")
    else:
        with opts.score.open(encoding="utf8") as f:
            print(score((target for _,target in pairs),map(json.loads,f)))
