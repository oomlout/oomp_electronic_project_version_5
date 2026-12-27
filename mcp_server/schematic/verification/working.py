"""Audit the schematic corpus without generating missing assets or invoking KiCad."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import sys

import pymupdf
from mcp_server.schematic.working import cache_key, cached, cli, folder
from mcp_server.storage.working import ROOT, LOCK, board_dir, save


def audit(key):
    base = board_dir(key)
    name,files = cli.inputs(base)
    if not files:
        return None
    pair = cached(base,cache_key(name,files),pdf=True)
    if pair is None:
        raise ValueError("Missing or stale schematic package")
    report,pdf = pair
    if report["board_id"]!=key:
        raise ValueError("Wrong board ID")
    with LOCK, pymupdf.open(stream=pdf,filetype="pdf") as doc:
        if len(doc)!=len(report["sheets"]) or any(p.rect.is_empty for p in doc):
            raise ValueError("Invalid PDF or sheet count")
    if sum(p["net"] is not None for s in report["symbols"] for p in s["pins"])!=report["counts"]["terminals"]:
        raise ValueError("Different net and symbol terminal totals")
    total = sum((folder(base)/n).stat().st_size for n in ("manifest.json","netlist.json","sheets.pdf"))
    return report["counts"], total, report.get("scope","project"),report["warnings"]


def main():
    keys = sorted(p.parent.name for p in (ROOT/"config/part_details").glob("*/working.yaml"))
    if not keys:
        raise ValueError("No project definitions")
    totals = Counter()
    missing, warnings, errors = [], [], []
    def safe(key):
        try:
            return audit(key)
        except Exception as exc:
            return str(exc)
    with ThreadPoolExecutor(max_workers=5) as pool:
        for key,result in zip(keys,pool.map(safe,keys)):
            if result is None:
                missing.append(f"- [{key}](../parts/{key}/)")
            elif isinstance(result,str):
                errors.append(f"- {key} — {result}")
            else:
                counts,size,scope,notes = result
                totals.update(counts)
                totals[scope]+=1
                totals["bytes"]+=size
                totals["multi"]+=counts["sheets"]>1
                if notes:
                    warnings.append(f"- [{key}](../parts/{key}/oomp_normalized/mcp_assets/schematic/) — "+" ".join(notes))
    lines = ["# Schematic coverage","",
             f"**{len(keys)-len(missing)-len(errors):,} verified packages** across {len(keys):,} boards. "
             f"{len(missing)} lack a KiCad schematic and {len(errors)} failed verification.","",
             "The check compares source and asset hashes, project IDs, PDF pages and terminal counts. "
             "It does not assess circuit correctness. [Using the schematic tools](../mcp_server/README.md#inspect-a-schematic)",
             "", "| Evidence | Count |", "| --- | ---: |",
             f"| Project exports | {totals['project']:,} |",f"| Isolated sheets without parents | {totals['isolated_sheet']:,} |",
             f"| Multi-sheet designs | {totals['multi']:,} |",f"| Sheets | {totals['sheets']:,} |",
             f"| Netlist components | {totals['symbols']:,} |",f"| Nets | {totals['nets']:,} |",
             f"| Terminal assignments | {totals['terminals']:,} |",f"| Sheet labels | {totals['labels']:,} |",
             f"| Storage (MiB) | {totals['bytes']/2**20:,.1f} |"]
    for label,rows in (("Verification failures",errors),("Source notes",warnings),("No normalized schematic",missing)):
        if rows:
            lines.extend(["",f"## {label}","",*rows])
    save(ROOT/"report/mcp_schematics.md",("\n".join(lines)+"\n").encode())
    print(lines[2],*errors[:5],sep="\n")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
