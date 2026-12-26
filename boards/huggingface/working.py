"""Assemble a publication tree from the frozen KiCad training release, without a Hub connection."""
from collections import Counter,defaultdict
from pathlib import Path
import argparse
import csv
import json
import shutil

import pyarrow.parquet as pq
import yaml
from dataset_generator.package import sha,preview,write_json,SPLITS
from dataset_generator.protocol import SUBSETS
from .audit import audit
from .overlap import overlap

HERE=Path(__file__).parent
EXAMPLE="8fa960a0897199ad7d7fdb48"


def md_table(counts):
    def fmt(label,row):
        return "| "+" | ".join([label,*[f"{row.get(s,0):,}" for s in SPLITS],f"{sum(row.values()):,}"])+" |"
    columns=["| Configuration | Train | Validation | Test | Total |","|---|---:|---:|---:|---:|"]
    total=Counter()
    for key in SUBSETS:
        columns.append(fmt(f"\u0060{key}\u0060",counts[key]))
        total.update(counts[key])
    return "\n".join(columns+[fmt("**All conversations**",total)])


def csv_file(path,header,rows):
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def build(source,dest,report=None):
    source,dest=Path(source),Path(dest)
    origin=sha(source/"SHA256SUMS")
    if origin!="7e0c5be191b471c63345c9e76435c46c75a91f2fbea73628b4f95364c032500d":
        raise ValueError("This card and illustration refer to release 7e0c5be191. Update the edition-specific counts and examples first.")
    entries=(source/"SHA256SUMS").read_text("utf8").splitlines()
    for line in entries:
        h,n=line.split("  ",1)
        if not (source/n).resolve().is_relative_to(source.resolve()) or sha(source/n)!=h:
            raise ValueError(n)
    dest.mkdir(parents=True,exist_ok=False)
    for name in ("data","kipilot","provenance"):
        shutil.copytree(source/name,dest/name)
    shutil.copyfile(source/".gitattributes",dest/".gitattributes")
    stats=json.loads((source/"provenance/build.json").read_bytes())
    a=audit(source) if report is None else json.loads(report.read_bytes())
    if a["subsets"]!=stats["subsets"]:
        raise ValueError("Unexpected input or audit")
    boards={x["board_id"]:x for x in map(json.loads,(dest/"provenance/boards.jsonl").read_text("utf8").splitlines())}
    by_repo=defaultdict(list)
    for board,b in boards.items():
        by_repo[b["repository"]].append(board)
    counts=a.pop("board_rows")
    csv_file(dest/"provenance/sources.csv",["repository","revision_labels","board_pairs","conversations","split","rights_status"],
        ((repo," ".join(sorted({boards[b]["revision"] for b in ids})),len(ids),sum(counts.get(b,0) for b in ids),
          boards[ids[0]]["split"],"unreviewed") for repo,ids in sorted(by_repo.items())))
    csv_file(dest/"provenance/board_counts.csv",["board_id","family","split","conversations","repository"],
        ((bid,b["family"],b["split"],counts.get(bid,0),b["repository"]) for bid,b in sorted(boards.items())))
    csv_file(dest/"provenance/task_counts.csv",["task",*SPLITS,"total"],
        ((k,*[v.get(s,0) for s in SPLITS],sum(v.values())) for k,v in sorted(a["tasks"].items())))
    ex=next(r for b in pq.ParquetFile(dest/"data/schematic_to_pcb/train-00000.parquet").iter_batches()
            for r in b.to_pylist() if r["id"]==EXAMPLE)
    if ex["split"]!="train" or len(ex["images"])!=2:
        raise ValueError("Illustration must come from training")
    preview(dest,{"route_gap":ex},stats)
    a.update(source_manifest_sha256=origin,example_id=EXAMPLE,
             parquet_bytes=sum(p.stat().st_size for p in (dest/"data").rglob("*.parquet")))
    a.pop("preview_candidate",None)
    write_json(dest/"provenance/statistics.json",a)
    (dest/"examples").mkdir()
    for name in ("verify_release.py",):
        shutil.copyfile(HERE/name,dest/"examples"/name)
    shutil.copyfile(source/"loader.py",dest/"examples/loader.py")
    ex["images"]=["preview/schematic.png","preview/copper.png"]
    write_json(dest/"examples/route_gap.json",ex)
    write_json(dest/"examples/route_gap_tools.json",[t for t in json.loads((dest/"kipilot/tools.json").read_bytes())
                                                    if t["function"]["name"] in ex["tool_names"]])
    overlap(dest,dest/"provenance/overlap.csv")
    finish(source,dest,a)


def finish(source,dest,a):
    for name in ["DATA_FORMAT.md","SOURCES.md","LICENSE.md"]:
        shutil.copyfile(HERE/name,dest/name)
    config=yaml.safe_load((source/"README.md").read_text("utf8").split("---",2)[1])
    config.update(pretty_name="OOMP KiCad Design",license="other",license_name="mixed-upstream-rights",
         license_link="LICENSE.md",size_categories=["100K<n<1M"],language=["en"],
         tags=["kicad","pcb","schematics","electronics","tool-calling","multimodal","mcp","synthetic","instruction-tuning"],
         task_categories=["text-generation"],viewer=True)
    with (dest/"README.md").open("w",encoding="utf8",newline="\n") as f:
        f.write("---\n"+yaml.safe_dump(config,sort_keys=False,allow_unicode=True)+"---\n\n")
        card=(HERE/"CARD.md").read_text("utf8").replace("{{table}}",md_table(a["subsets"]))
        for k in ("unique_pngs","shared_pngs","cross_split_dialogues_with_images"):
            card=card.replace("{{"+k+"}}",f"{a[k]:,}")
        for i in range(3):
            card=card.replace("{{images"+str(i)+"}}",f"{a['images_per_record'].get(str(i),a['images_per_record'].get(i,0)):,}")
        if "{{" in card:
            raise ValueError("Unexpanded field in card")
        f.write(card+"\n")
    allfiles=sorted(p for p in dest.rglob("*") if p.is_file() and p.name!="SHA256SUMS")
    (dest/"SHA256SUMS").write_text("".join(f"{sha(p)}  {p.relative_to(dest).as_posix()}\n" for p in allfiles),
                                      encoding="utf8",newline="\n")
    print(len(allfiles)+1,"files",dest)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source",type=Path)
    cli.add_argument("dest",type=Path)
    cli.add_argument("--report",type=Path)
    args=cli.parse_args()
    build(args.source,args.dest,args.report)
