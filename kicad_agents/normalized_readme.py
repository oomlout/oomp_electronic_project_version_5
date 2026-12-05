"""Write the board overview using the evidence from one normalized build."""
from collections import Counter, defaultdict
from urllib.parse import quote

import yaml

from kicad_agents.work_queue import load_json
from project_config import BOARD_VIEWER_ROUTES, PAGES_URL


def cell(value):
    return str(value or "—").replace("|", r"\|").replace("\n", " ")


def board_readme(original, outputs, coverage):
    source = yaml.safe_load((original / "source_manifest.yaml").read_bytes())
    oomp = outputs / "oomp"
    presentation = outputs / "presentation"
    matches = load_json(oomp / "matches.json")["references"]
    summary = load_json(presentation / "part_counts.json")
    unmatched = load_json(presentation / "unmatched_parts.json")["components"]
    production = oomp / "production"
    placements = {p["reference"]: p["status"] for p in coverage["placements"]} if coverage else {}
    groups = defaultdict(list)
    for ref, match in matches.items():
        if match["accepted"]:
            key = match["oomp_id"], " ".join(match["reasons"]), placements.get(ref, "no footprint" if coverage else "awaiting render")
            groups[key].append(ref)
    count = sum(map(len, groups.values()))
    total = count + len(unmatched)
    ratio = f" ({count / total:.1%})" if total else ""
    media = "oomp_normalized/presentation"
    cad = "oomp_normalized/oomp"
    lines = [f"# {source['upstream_design']}", ""]
    if (presentation/'images/pcb_studio.png').is_file():
        lines += [f"![Studio render of the populated PCB]({media}/images/pcb_studio.png)", ""]
    views = [("Board explorer", "board_explorer.html"), ("Interactive BOM", "ibom.html"),
             ("Schematic", "data/generated_data/src/schematic.svg"),
             ("Front", "images/pcb_front.png"), ("Back", "images/pcb_back.png")]
    board_url = f"{PAGES_URL.rstrip('/')}/parts/{quote(original.parents[1].name, safe='')}"
    links = []
    for label, path in views:
        if (presentation/path).is_file():
            url = f"{board_url}/{BOARD_VIEWER_ROUTES[path]}" if path in BOARD_VIEWER_ROUTES else f"{media}/{path}"
            links.append(f"[{label}]({url})")
    if links:
        lines += [" · ".join(links), ""]
    assembly = (f"The last render placed {coverage['counts']['placed']} component models."
                if coverage else "Assembly placement coverage is unavailable.")
    lines += [
        "## Component matching", "",
        f"OOMP matched **{count} of {total} eligible references{ratio}**. "
        f"Those matches cover {len({key[0] for key in groups})} distinct catalogue entries. "
        f"The matcher excluded {summary['non_physical_symbol_count']} other references. "
        f"The PCB contains {summary['pcb_footprint_count']} footprints. "
        f"{assembly}", "",
        "### Matched parts", "",
        "| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |",
        "| --- | ---: | --- | --- | --- |",
    ]
    for (identifier, evidence, placement), refs in groups.items():
        lines.append(f"| {', '.join(map(cell, refs))} | {len(refs)} | `{identifier}` | "
                     f"{cell(evidence)} | {cell(placement)} |")
    if not count:
        lines.append("| — | 0 | — | No accepted matches | — |")
    lines += ["", "### Unmatched parts", ""]
    if unmatched:
        lines += ["| Reference | Source value | Footprint | Why the match failed |",
                  "| --- | --- | --- | --- |"]
        for row in unmatched:
            fields = row["fields"]
            reasons = " ".join(row["match"]["reasons"])
            lines.append(f"| {cell(row['reference'])} | {cell(fields['value'])} | "
                         f"{cell(fields['footprint'])} | {cell(reasons)} |")
    else:
        lines.append("Every eligible reference has an accepted OOMP match.")
    lines += [
        "", f"[Per-reference match evidence]({cad}/matches.json) · [Part counts]({media}/part_counts.json) · "
        f"[Unmatched records]({media}/unmatched_parts.json)", "",
        "## Conversion and fabrication", "",
    ]
    validation = load_json(oomp/'validation.json')
    if validation:
        lines += [f"Conversion validation **{validation['status']}**. The netlist check reports that "
                  f"{validation['netlist_comparison']}. [Conversion validation]({cad}/validation.json)", ""]
    status_path = production/'data/generation_status.yaml'
    if status_path.is_file():
        status = yaml.safe_load(status_path.read_bytes())
        drc = load_json(production/'data/drc.json')
        severities = Counter(row["severity"] for row in drc["violations"])
        lines += [
            f"The last fabrication report lists **{len(drc['violations'])} DRC violations** "
            f"({severities['error']} errors and {severities['warning']} warnings) and "
            f"**{len(drc['unconnected_items'])} unconnected items**. "
            f"{status['components_missing_lcsc']} components lack a verified LCSC order code.", "",
            f"[DRC report]({cad}/production/data/drc.json) · [Missing order codes]({cad}/production/bom_missing_lcsc.csv) · "
            f"[Fabrication outputs]({cad}/production/)", ""]
    else:
        lines += ["Fabrication outputs have not been generated.", ""]
    links = [f"[Original {source['format'].upper()} files](oomp_normalized/original/)",
             "[Converted KiCad files](oomp_normalized/original_converted/)"]
    if (oomp/'working.kicad_pcb').exists():
        links.append(f"[OOMP CAD]({cad}/)")
    if source.get('upstream_repository'):
        links.append(f"[Upstream repository]({source['upstream_repository'].removesuffix('.git')})")
    lines += [" · ".join(links), ""]
    return "\n".join(lines)
