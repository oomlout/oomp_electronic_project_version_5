"""Refresh only the dated inventory in the repository README, without running a build."""
from collections import Counter
from datetime import date
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
START = "<!-- project-status:start -->"
END = "<!-- project-status:end -->"


def inventory(parts):
    totals = Counter()
    for board in parts.glob("oomp_project_*"):
        if not board.is_dir():
            continue
        totals["records"] += 1
        base = board / "oomp_normalized"

        def available(path):
            return path.is_file() and path.stat().st_size > 0

        if available(base / "original/working.brd"):
            totals["eagle"] += 1
        elif available(base / "original/working.kicad_pcb"):
            totals["kicad"] += 1
        totals["converted"] += available(base / "original_converted/working.kicad_pcb")
        media = base / "presentation"
        matches = base / "oomp/matches.json"
        unmatched = media / "unmatched_parts.json"
        if available(matches) and available(unmatched):
            totals["reports"] += 1
            refs = json.loads(matches.read_bytes())["references"]
            totals["accepted"] += sum(bool(r["accepted"]) for r in refs.values())
            totals["unmatched"] += len(json.loads(unmatched.read_bytes())["components"])
        totals["pages"] += available(board / "README.md")
        totals["sheets"] += available(media / "board_reference.pdf")
        totals["guides"] += all(available(media / "images" / name) for name in ("dimensions_a4.pdf", "pinout.pdf"))
        totals["interactive"] += all(available(media / name) for name in ("board_explorer.html", "ibom.html"))
        totals["renders"] += available(media / "images/pcb_studio.png")
        totals["cad"] += available(base / "oomp/working.kicad_pcb")
        totals["production"] += all(available(base / "oomp/production" / name)
                                    for name in ("gerbers_jlc.zip", "bom_jlc.csv", "cpl_jlc.csv"))
    return totals


def status(t, today):
    sources = t["eagle"] + t["kicad"]
    eligible = t["accepted"] + t["unmatched"]
    rate = f" ({t['accepted'] / eligible:.1%})" if eligible else ""
    return f"""**{today:%d %B %Y}** · {t['records']:,} board records, including revisions. {sources:,} have a source PCB ({t['eagle']:,} Eagle and {t['kicad']:,} KiCad). {t['records'] - sources:,} still need source files.

| Available in this checkout | Boards |
| --- | ---: |
| Converted or native KiCad PCB | {t['converted']:,} |
| Component match and exception reports | {t['reports']:,} |
| Board README | {t['pages']:,} |
| Printable board reference | {t['sheets']:,} |
| Dimensioned outline and connector guide | {t['guides']:,} |
| Board explorer and interactive BOM | {t['interactive']:,} |
| OOMP KiCad PCB | {t['cad']:,} |
| Gerber archive, assembly BOM and placement file | {t['production']:,} |
| Blender studio render | {t['renders']:,} |

Across the saved reports, OOMP matched **{t['accepted']:,} of {eligible:,} eligible references{rate}**. **{t['unmatched']:,}** remain unmatched. Each occurrence counts separately, even when several boards use the same part."""


def main():
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise ValueError("Expected one project status block in README.md")
    totals = inventory(ROOT / "parts")
    if not totals["records"]:
        raise ValueError("No project folders found")
    block = status(totals, date.today())
    updated = text.split(START)[0] + START + "\n" + block + "\n" + END + text.split(END)[1]
    if text != updated:
        path.write_text(updated, encoding="utf-8", newline="\n")
    print(block)


if __name__ == "__main__":
    main()
