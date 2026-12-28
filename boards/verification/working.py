"""Audit registered projects and write a collection report without changing boards."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import csv
import json
import re

import pymupdf
import yaml

from boards.definitions.working import identifier, read
from boards.definitions.sources.working import checked
from project_config import ROOT


def digest(file):
    return sha256(file.read_bytes()).hexdigest()


def inspect_board(path):
    board = path.parents[3] / "parts" / path.parent.name
    normalized = board / "oomp_normalized"
    media = normalized / "presentation"
    info = yaml.load(path.read_bytes(), Loader=getattr(yaml,"CSafeLoader",yaml.SafeLoader))
    if identifier(info) != board.name:
        raise ValueError("Taxonomy and folder differ")
    original = path.parent / "original"
    source = read(original / "source_manifest.yaml")
    source_files = {f["path"]:f["sha256"] for f in source["files"]}
    if set(source_files) != set(info["source"]["files"]):
        raise ValueError("Configured files disagree with the original manifest")
    for name, expected in source_files.items():
        if digest(checked(original,name)) != expected or digest(checked(normalized/"original",name)) != expected:
            raise ValueError("Review changed source " + name)
    cad = info["cad"]
    row = dict(board=board.name, status=cad["status"], files=len(source_files),
               reason=cad.get("reason",""), pins=len(cad.get("pins",[])),
               components=len(cad.get("components",[])), matches=cad.get("match_source","missing"),
               views=0, sheets=0, bytes=0)
    for file in ("README.md","README_AI.md"):
        if not (board/file).is_file():
            raise FileNotFoundError(file)
    if row["status"] == "missing_cad":
        return row
    if digest(checked(normalized,cad["pcb"])) != cad["pcb_sha256"]:
        raise ValueError("PCB changed since extraction")
    package = json.loads((normalized / "generated_reference.json").read_bytes())
    from boards.presentation.working import fingerprint
    metadata = board / "working.yaml"
    words = read(metadata).get("bip_39_3_word_space","") if metadata.is_file() else ""
    if fingerprint(path, words, media) != package.get("signature"):
        raise ValueError("Stale board reference. Rerun make.bat all --assets-only")
    files = package["files"]
    required = {"board_reference.pdf", "contact_sheet.pdf", "survey.png", "contact_sheet.png", "bom.csv"}
    expected = 1
    if row["status"] == "ready":
        required.add("pinout.csv")
        for name in ("dimensions_a4","pinout"):
            required.update("images/" + name + ext for ext in (".pdf",".svg",".png"))
        expected += max(1, (len(cad["holes"])+16)//17) + max(1, (row["pins"]+17)//18)
        if min(cad["width"],cad["height"]) <= 0:
            raise ValueError("Invalid outline size")
    if required - files.keys():
        raise ValueError(f"Missing {sorted(required - files.keys())}")
    for name, sha in files.items():
        asset = checked(media, name)
        if digest(asset) != sha:
            raise ValueError("Modified reference asset " + name)
        row["bytes"] += asset.stat().st_size
    for filename, count in (("pinout.csv",row["pins"]),("bom.csv",row["components"])):
        if filename in files:
            with (media/filename).open(encoding="utf-8-sig",newline="") as stream:
                if sum(1 for _ in csv.DictReader(stream)) != count:
                    raise ValueError(f"Check {filename} rows")
    human = (board/"README.md").read_text(encoding="utf-8")
    links = human.partition("<!-- oomp:reference:start -->")[2].partition("<!-- oomp:reference:end -->")[0]
    if "board_reference.pdf" not in links:
        raise ValueError("Missing README reference links")
    for link in re.findall(r"\]\(([^)]+)\)",links):
        if not checked(board,link).is_file():
            raise ValueError("Broken reference link " + link)
    row["views"] = len(files)
    row["sheets"] = expected
    return row


def inspect(path):
    try:
        return inspect_board(path)
    except Exception as exc:
        return dict(board=path.parent.name,status="error",reason=str(exc))


def verify_pdfs(row):
    if not row.get("sheets"):
        return
    media = ROOT / "parts" / row["board"] / "oomp_normalized/presentation"
    for name, count in (("board_reference.pdf",1),("contact_sheet.pdf",row["sheets"])):
        with pymupdf.open(media / name) as doc:
            if doc.is_repaired or len(doc) != count or any(page.rect != pymupdf.Rect(0,0,842,595) for page in doc):
                raise ValueError("Check page count or size in " + name)


def markdown(rows):
    totals = Counter(r["status"] for r in rows)
    matches = Counter(r.get("matches") for r in rows)
    empty = [r for r in rows if r["status"]=="ready" and not r.get("pins")]
    total = lambda field: sum(r.get(field,0) for r in rows)
    lines = ["# Board asset coverage", "", "[Board definitions](../config/part_details/README.md) · "
             "[Build commands](../BUILDING.md#local-board-builds)", "",
             "| Checked | Count |","| --- | ---: |",
             f"| Definitions | {len(rows):,} |",
             f"| Original files verified | {total('files'):,} |",
             f"| Complete reference packages | {totals['ready']:,} |",
             f"| PCB without usable outline | {totals['missing_outline']:,} |",
             f"| Missing CAD | {totals['missing_cad']:,} |",
             f"| Verification errors | {totals['error']:,} |",
             f"| CAD records using saved match results | {matches['current']:,} |",
             f"| Component rows | {total('components'):,} |",
             f"| Connector pad rows | {total('pins'):,} |",
             f"| Outlined PCBs with no inferred connector pads | {len(empty):,} |",
             f"| Published reference files | {total('views'):,} |",
             f"| Reference files, MiB | {total('bytes')/1048576:,.1f} |",
             "", "A complete package includes a printable overview, dimension sheet, connector guide, CSV data, "
             "previews and combined PDF. Counts cover the generated reference package. Existing renders, interactive "
             "pages and optional KiCad exports have separate coverage.", "",
             "The audit compares input and output hashes, CSV rows, A4 page counts and README reference links. "
             "Review connector identities and inferred functions against the schematic before use.", "",
             "## Boards needing attention", ""]
    exceptions = [r for r in rows if r["status"] != "ready" or r.get("matches") != "current"]
    for r in exceptions:
        key = r["board"]
        problem = r["reason"] or "Match evidence " + str(r.get("matches"))
        lines.append(f"- [{key}](../parts/{key}/README.md) · {problem}")
    if not exceptions:
        lines.append("No outstanding file checks.")
    if empty:
        lines += ["", "<details>", f"<summary>Review {len(empty)} boards without detected connectors</summary>",
                  "", "This includes designs that may have no connectors. Check edge contacts, solder pads "
                  "and custom footprints before assigning pin functions. See the [override example]"
                  "(../config/part_details/README.md#review-a-connector).", ""]
        for row in empty:
            key = row["board"]
            lines.append(f"- [{key}](../parts/{key}/README.md)")
        lines += ["", "</details>"]
    return "\n".join(lines)+"\n"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=3)
    args = parser.parse_args()
    paths = sorted((ROOT/"config/part_details").glob("*/working.yaml"))
    if not paths:
        raise FileNotFoundError("No definitions")
    rows = []
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for row in pool.map(inspect, paths):
            # PyMuPDF requires single-threaded document handling.
            try:
                verify_pdfs(row)
            except Exception as exc:
                row.update(status="error",reason=str(exc))
            rows.append(row)
            if len(rows)%100==0:
                print(f"Checked {len(rows)} of {len(paths)}",flush=True)
    report = ROOT / "report/board_assets.md"
    report.parent.mkdir(parents=True,exist_ok=True)
    report.write_text(markdown(rows),encoding="utf-8",newline="\n")
    data = ROOT / "build/board_assets/verified.json"
    data.parent.mkdir(parents=True,exist_ok=True)
    data.write_text(json.dumps(rows,indent=2),encoding="utf-8")
    print(Counter(r["status"] for r in rows),report)
    return int(any(r["status"]=="error" for r in rows))


if __name__ == "__main__":
    raise SystemExit(main())
