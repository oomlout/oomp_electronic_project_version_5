"""Exercise selection and validation on the full corpus without publishing or rendering images."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from unittest.mock import patch
import sys

from boards.dataset.working import inventory
from .working import one_board
from .protocol import validate


def inspect(meta):
    # Stub expensive drawing only. Keep all board, prompt, call and repair logic.
    with patch("dataset_generator.schematic.crop",return_value=b"x"), \
         patch("dataset_generator.schematic.wire_image",return_value=b"x"), \
         patch("dataset_generator.pcb.copper",return_value=b"x"):
        try:
            _,rows=one_board((meta,18))
            for r in rows:
                validate(r)
            return Counter(r["task"] for r in rows),None
        except Exception as exc:
            return Counter(),(meta["board_id"],str(exc)[:350])


if __name__=="__main__":
    rows,_=inventory()
    next(r for r in rows if r["split"]=="train")["intro"]=True
    total=Counter()
    errors=[]
    with ProcessPoolExecutor(max_workers=4) as pool:
        for i,(result,err) in enumerate(pool.map(inspect,rows),1):
            total.update(result)
            if err:
                print(err,flush=True)
                errors.append(err)
            if i%100==0:
                print(i,sum(total.values()),flush=True)
    print(len(rows),sum(total.values()),total,"errors",len(errors))
    sys.exit(bool(errors))
