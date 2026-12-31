"""Write the board overview using the evidence from one normalized build."""
from collections import Counter, defaultdict
from filecmp import cmp
from functools import lru_cache
from urllib.parse import quote

import yaml

from kicad_agents.work_queue import load_json
from project_config import BOARD_VIEWER_ROUTES, HOLDER_URL, PAGES_URL, PROJECT_URL, ROOT


DOWNLOADS = {'board_explorer.html': 'Board explorer', 'ibom.html': 'Interactive BOM'}


def github_viewer_url(board_id, filename):
    if filename not in DOWNLOADS:
        raise ValueError(filename)
    return (f"{PROJECT_URL.rstrip('/')}/blob/main/parts/{quote(board_id, safe='')}"
            f"/oomp_normalized/presentation/{filename}")


def github_viewer_links(text, board_id, presentation):
    """Replace only this board's old Pages links when the downloads exist."""
    for filename,label in DOWNLOADS.items():
        old = f"{PAGES_URL.rstrip('/')}/parts/{quote(board_id, safe='')}/{BOARD_VIEWER_ROUTES[filename]}"
        target = presentation/filename
        if old in text and target.is_file() and target.stat().st_size:
            url = github_viewer_url(board_id, filename)
            text = text.replace(f"[{label}]({old})", f"[{label} on GitHub]({url})").replace(old,url)
    return text


@lru_cache(maxsize=1)
def holder_directories():
    """Keep README builds independent of a local checkout of the holder repo."""
    return yaml.safe_load((ROOT / "config/holders.yaml").read_bytes()) or {}


def holder_link(board_id):
    from boards.definitions.working import definition_path, read
    source = definition_path(ROOT, board_id)
    holder = read(source).get("holder_id") if source.is_file() else holder_directories().get(board_id)
    if holder:
        return f"[3D-printable OOBB holder]({HOLDER_URL}/tree/main/parts/{quote(holder, safe='')}/)"
    return f"[OOBB holder catalogue]({HOLDER_URL})"


def cell(value):
    return str(value or "—").replace("|", r"\|").replace("\n", " ")


def board_images(presentation):
    """Prefer the studio render and the full-size OOMP component drawing."""
    images = presentation / "images"
    drawings = presentation / "data/generated_data/src"
    media = "oomp_normalized/presentation"

    def available(path):
        return path.is_file() and path.stat().st_size > 0

    def drawing(stem, copy=None):
        paths = [drawings / f"{stem}.png"]
        if copy:
            paths.append(images / copy)
        paths.extend([drawings / f"{stem}.svg", drawings / f"{stem}_300.png"])
        return next((path for path in paths if available(path)), None)

    def embed(label, path):
        url = f"{media}/{quote(path.relative_to(presentation).as_posix())}"
        preview = presentation / "previews" / (path.stem + ".webp")
        if available(preview):
            return f"[![{label}]({media}/previews/{preview.name})]({url})"
        return f"![{label}]({url})"

    renders = [
        ("Studio render with available component models", images / "pcb_studio.png"),
        ("KiCad 3D view", images / "pcb_3d_populated.png"),
        ("Isometric view", images / "pcb_isometric.png"),
    ]
    renders = [(label, path) for label, path in renders if available(path)]
    lines = []
    if renders:
        lines += [embed(*renders.pop(0)), ""]
    front = drawing("board", "pcb_front.png")
    if front:
        lines += ["## OOMP component placement", "", embed("OOMP component placement", front), ""]

    back = drawing("board_bottom", "pcb_back.png")
    views = renders + [
        ("Back placement", back),
        ("Mechanical drawing", drawing("board_mechanical")),
    ]
    for label, stem, face in (("Front pin labels", "board_pins", front),
                              ("Back pin labels", "board_pins_bottom", back)):
        pins = drawing(stem)
        if pins and (not face or not cmp(pins, face, shallow=False)):
            views.append((label, pins))
    views = [(label, path) for label, path in views if path]
    if views:
        lines += ["## Other board views", ""]
        for start in range(0, len(views), 2):
            pair = views[start:start + 2]
            lines += ["| " + " | ".join(label for label, _ in pair) + " |",
                      "| " + " | ".join(":---:" for _ in pair) + " |",
                      "| " + " | ".join(embed(label, path) for label, path in pair) + " |", ""]
    return lines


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
    views = [("Functional blocks", "functional_blocks.html"),
             ("Board explorer", "board_explorer.html"), ("Interactive BOM", "ibom.html"),
             ("Schematic", "data/generated_data/src/schematic.svg"),
             ("Front", "images/pcb_front.png"), ("Back", "images/pcb_back.png")]
    board_id = original.parents[1].name
    board_url = f"{PAGES_URL.rstrip('/')}/parts/{quote(board_id, safe='')}"
    links = []
    for label, path in views:
        if (presentation/path).is_file() and (presentation/path).stat().st_size:
            if path in DOWNLOADS:
                label += ' on GitHub'
                url = github_viewer_url(board_id, path)
            else:
                url = f"{board_url}/{BOARD_VIEWER_ROUTES[path]}" if path in BOARD_VIEWER_ROUTES else f"{media}/{path}"
            links.append(f"[{label}]({url})")
    if (presentation / "images/schematic.svg").is_file():
        links.append(f"[Schematic sheets]({media}/images/schematic.svg)")
    for name, file in (("Bare STEP","bare.step"), ("Assembly STEP","interface.step"),
                       ("DRC","working.kicad.drc"), ("ERC","working.kicad.erc")):
        if (oomp / file).is_file():
            links.append(f"[{name}]({cad}/{file})")
    links.append(holder_link(board_id))
    lines += [" · ".join(links), ""]
    lines += board_images(presentation)
    assembly = "Assembly placement coverage is unavailable."
    if coverage:
        placed = coverage["counts"]["placed"]
        assembly = f"The last render placed {placed} component model{'s' if placed!=1 else ''}."
        missing = [p["reference"] for p in coverage["placements"]
                   if p["status"] in ("missing_model","unmatched","placement_review")]
        if missing:
            assembly += " Check model coverage for " + ", ".join(cell(r) for r in missing) + "."
    mechanical = sum(len(refs) for (key,_,_),refs in groups.items()
                     if key.startswith("mechanical_mounting_hole_"))
    if mechanical:
        assembly += (f" The match total includes {mechanical} mounting "
                     f"hole{'s' if mechanical!=1 else ''}. The component BOM excludes them.")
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
        lines.append(f"| {', '.join(map(cell, refs))} | {len(refs)} | [`{identifier}`](https://oom.lt/{identifier}) | "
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
    content = "\n".join(lines)
    record = load_json(outputs / "generated_reference.json", {})
    if record.get("files"):
        from boards.presentation.publication.working import add_links
        content = add_links(content,record["files"],source.get("eagle_via_array"))
    return content
