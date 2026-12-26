"""Flag held-out rows with exact matches in earlier splits. Never change a row."""
import csv
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import pyarrow.parquet as pq


def overlap(root,out):
    root=Path(root)
    images={}
    dialogues={}
    summary={}
    with Path(out).open("w",encoding="utf8",newline="") as f:
        w=csv.writer(f)
        w.writerow(["id","split","task","match_train_dialogue","match_train_image","match_validation_dialogue","match_validation_image"])
        for split in ("train","validation","test"):
            c=Counter()
            for path in sorted((root/"data").glob("*/"+split+"-*.parquet")):
                for batch in pq.ParquetFile(path).iter_batches(batch_size=96,columns=["id","task","messages","images"]):
                    for r in batch.to_pylist():
                        blobs=[sha256(x["bytes"]).digest() for x in r["images"]]
                        key=sha256(json.dumps(r["messages"],sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()+b"".join(blobs)).digest()
                        flags=[]
                        for prior in ("train","validation"):
                            earlier=prior!=split and split!="train"
                            flags.extend([int(earlier and prior in dialogues.get(key,set())),
                                int(earlier and any(prior in images.get(x,set()) for x in blobs))])
                        if any(flags):
                            w.writerow([r["id"],split,r["task"],*flags])
                            c["flagged"]+=1
                            if any(flags[:2]):
                                c["training_match"]+=1
                        dialogues.setdefault(key,set()).add(split)
                        for x in blobs:
                            images.setdefault(x,set()).add(split)
                        c["rows"]+=1
            summary[split]=dict(c)
    print(summary)
    print("shared",sum(len(x)>1 for x in images.values()),sum(len(x)>1 for x in dialogues.values()))
    return summary


if __name__=="__main__":
    import sys
    overlap(sys.argv[1],sys.argv[2])
