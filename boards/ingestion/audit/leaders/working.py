"""Read published PDF vectors and check each leader against the saved pad table."""
import argparse
from collections import Counter
from datetime import datetime
from itertools import combinations
import json
from math import dist

import yaml

from boards.ingestion.pinout_refresh.working import KEY, VERSION, verify_table
from boards.ingestion.status.working import STATE, events
from project_config import ROOT


def segments(page, width):
    """Ignore registration marks, the outline and table rulings."""
    for shape in page.get_drawings():
        color = shape.get("color")
        if not color or any(abs(v-w)>.001 for v,w in zip(color,(0,.39,.43))):
            continue
        if abs((shape.get("width") or 0)-width)>.001:
            continue
        items = shape["items"]
        if len(items)==1 and items[0][0]=="l":
            yield tuple(items[0][1]),tuple(items[0][2])


def verify_segments(leaders, expected):
    """One vector per contact in CSV order, including coincident projections."""
    if len(leaders)!=len(expected):
        raise ValueError(f"{len(leaders)} leaders for {len(expected)} contacts")
    for n,((a,b),point) in enumerate(zip(leaders,expected),1):
        if dist(a,point)>.002:
            raise ValueError(f"Leader {n} starts away from the pad")
        if b[0] not in (113,348) or not 120.99<=b[1]<=441.01:
            raise ValueError(f"Leader {n} misses the label column")
    for (a,b),(c,d) in combinations(leaders,2):
        if b[0]==d[0] and abs(b[1]-d[1])<24.99:
            raise ValueError("Label baselines overlap")
        if intersect(a,b,c,d):
            raise ValueError("Crossed leaders")


def intersect(a,b,c,d):
    # Intersect the rendered segments independently of the layout routine.
    dx,dy = b[0]-a[0], b[1]-a[1]
    ux,uy = d[0]-c[0], d[1]-c[1]
    det = dx*uy-dy*ux
    if abs(det)<1e-8:
        return False
    x,y = c[0]-a[0], c[1]-a[1]
    t,s = (x*uy-y*ux)/det, (x*dy-y*dx)/det
    return 0<t<1 and 0<s<1


def traces(page):
    """Read each teal callout as a single multisegment path including its stub."""
    for shape in page.get_drawings():
        color = shape.get("color")
        if not color or any(abs(v-w)>.001 for v,w in zip(color,(0,.39,.43))):
            continue
        if abs((shape.get("width") or 0)-.85)>.001:
            continue
        items = shape["items"]
        if any(item[0]!="l" for item in items):
            raise ValueError("Expected straight trace segments")
        yield [tuple(items[0][1])]+[tuple(item[2]) for item in items]


def verify_traces(paths, expected):
    if len(paths)!=len(expected):
        raise ValueError(f"{len(paths)} traces for {len(expected)} contacts")
    for n,(path,point) in enumerate(zip(paths,expected),1):
        if dist(path[0],point)>.002:
            raise ValueError(f"Leader {n} starts away from the pad")
        x,y = path[-1]
        if x not in (105,356) or not 120.99<=y<=441.01 or path[-2][1]!=y:
            raise ValueError(f"Leader {n} misses the label column")
        for a,b in zip(path,path[1:]):
            dx,dy = abs(b[0]-a[0]),abs(b[1]-a[1])
            if min(dx,dy)>.001 and (abs(dx-dy)>.001 or max(dx,dy)>5.001):
                raise ValueError("Expected an axial run or short 45 degree bevel")
    for left,right in combinations(paths,2):
        if left[-1][0]==right[-1][0] and abs(left[-1][1]-right[-1][1])<24.99:
            raise ValueError("Label baselines overlap")
        for a,b in zip(left,left[1:]):
            for c,d in zip(right,right[1:]):
                if intersect(a,b,c,d):
                    raise ValueError("Crossed traces")



def inspect(key, *, current_only=False):
    import pymupdf
    from boards.presentation.pinout.working import viewport
    if not KEY.fullmatch(key):
        raise ValueError("Expected a published board ID")
    path = ROOT/"config/part_details"/key/"working.yaml"
    data = yaml.load(path.read_bytes(),Loader=getattr(yaml,"CSafeLoader",yaml.SafeLoader))
    media = ROOT/"parts"/key/"oomp_normalized/presentation"
    count = verify_table(data,media)
    cad = data["cad"]
    with pymupdf.open(media/"images/pinout.pdf") as doc:
        if not count:
            if len(doc)!=1:
                raise ValueError("Unexpected page count for a guide without contacts")
            return dict(empty=1)
        version = doc.metadata.get("keywords")
        if version != VERSION and (current_only or version != "OOMP pinout 2"):
            raise ValueError("Previous guide layout")
        if len(doc)!=(count+17)//18:
            raise ValueError("Incorrect guide page count")
        for n,page in enumerate(doc):
            visible = cad["pins"][n*18:n*18+18]
            xy,_,_ = viewport(cad,visible)
            try:
                expected = [xy(r["x"],r["y"]) for r in visible]
                if version=="OOMP pinout 2":
                    verify_segments(list(segments(page,.8)),expected)
                else:
                    verify_traces(list(traces(page)),expected)
            except ValueError as exc:
                raise ValueError(f"Page {n+1}: {exc}") from exc
        return dict(boards=1,pages=len(doc),contacts=count)


def timestamp(value):
    instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if instant.tzinfo is None:
        raise ValueError("Include the UTC offset in the build start time")
    return instant


def published_since(rows, start):
    """Skip work in progress, failed retries and jobs started before the cutoff."""
    started, ready = {}, {}
    for row in rows:
        key = row["id"]
        if row["status"] == "building":
            started[key] = timestamp(row["time"])
        if row["status"] == "assets_checked" and key in started and started[key] >= start:
            ready[key] = None
        else:
            ready.pop(key, None)
    return list(ready)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("ids",nargs="*",help="Default to completed pinout refresh receipts")
    scope = cli.add_mutually_exclusive_group()
    scope.add_argument("--all",action="store_true",help="Check every saved board guide")
    scope.add_argument("--since",type=timestamp,metavar="ISO_TIME",
                       help="Require current traces on completed builds started since this timestamp")
    args = cli.parse_args()
    if args.ids and (args.all or args.since):
        cli.error("Choose individual IDs, --since or --all")
    if args.since:
        ids = published_since(events(STATE/"builds.jsonl"), args.since)
    elif args.all:
        ids = [path.parents[3].name for path in sorted(
            (ROOT/"parts").glob("oomp_project_github_*/oomp_normalized/presentation/images/pinout.pdf"))]
    elif args.ids:
        ids = args.ids
    else:
        ids = [r["id"] for r in events(STATE/"pinout_refresh.jsonl")
               if r["status"] in ("updated","current","no_pins")]
    summary, issues = Counter(), {}
    for key in dict.fromkeys(ids):
        try:
            summary.update(inspect(key, current_only=bool(args.since)))
        except (OSError,ValueError,KeyError,TypeError,RuntimeError,yaml.YAMLError) as exc:
            issues[key] = str(exc)
    print(json.dumps(dict(summary=summary,issues=issues),indent=2))
    return int(bool(issues) or not summary)


if __name__=="__main__":
    raise SystemExit(main())
