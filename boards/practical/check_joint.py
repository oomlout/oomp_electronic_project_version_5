"""Local, read-only sampling check. The release builder uses the actual parts manifest."""
import gzip
import json
import os
from pathlib import Path
import sqlite3
from collections import Counter

from dataset_generator.kicad_with_oomp.parts import identity
from .plan import QUOTAS,SPLITS,candidates,plan,pools


def from_cache():
    root=Path(os.environ["LOCALAPPDATA"])/"OOMP"
    cache=root/"retired-43f3169f5efed9.sqlite"
    if not cache.exists():
        cache=root/"kicad_with_oomp/43f3169f5efed9.sqlite"
    db=sqlite3.connect(cache.as_uri()+"?mode=ro",uri=True)
    split={}
    try:
        for (body,) in db.execute("select content from replies where request like '%get_component%'"):
            part=json.loads(gzip.decompress(body)).get("component")
            if isinstance(part,dict) and "id" in part:
                split[part["id"]]=identity(part)["split"]
    finally:
        db.close()
    return split


def check(inherited):
    parts=candidates()
    cases=list(plan(parts,inherited))
    if len({c["id"] for c in cases})!=1200:
        raise ValueError("Expected 1,200 exercise IDs")
    seen={}
    for (split,group),pool in pools(parts,inherited).items():
        for names in pool.values():
            for name in names:
                geometry=parts[name]["machine_pad_layout"]
                if inherited[name]!=split or seen.setdefault(geometry,split)!=split:
                    raise ValueError("Primary component or geometry changed split")
    for split in SPLITS:
        rows=[c for c in cases if c["split"]==split]
        factor=1 if split=="train" else 10
        if Counter(c["group"] for c in rows)!={k:v//factor for k,v in QUOTAS.items()}:
            raise ValueError("Category plan changed")
        if sum(c["transfer"] for c in rows)<200//factor:
            raise ValueError("Too few transfer candidates")
        print(split,len(rows),"exercises,",len({c["part"] for c in rows}),"primary IDs,",
              len({c["layout"] for c in rows}),"layouts,",sum(c["transfer"] for c in rows),"transfers")
    print("Component splits agree with the joint catalog. No data generated.")


if __name__=="__main__":
    check(from_cache())
