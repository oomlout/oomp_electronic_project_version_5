"""Aggregate reports, offline search and Markdown browse tables."""
from collections import Counter, defaultdict
import csv
from html import escape
import io
import json
from pathlib import Path
from .files import INDEX, NAV, REPORT, STATUS, encode, publish
from .survey import AXES, STATES

FIELDS = ("manufacturer", "board_pattern", "block_part_id", "interface", "connector_standard", "form_factor", "component_role", "component", "function", "orientation", "complexity", "gaps")
LABELS = ("Source owner", "Board pattern", "Functional block", "Interface", "Connector standard", "Form factor", "Component role", "Component", "MCP function hint", "Orientation", "Complexity", "Documentation gaps")


def md(value):
    return escape(str(value)).replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;").replace("\n", " ")


def reports(rows):
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, lineterminator="\n")
    fields = ["id", "title", "revision", "function_source", *FIELDS, "width", "height", "components",
              "pins", "layers", "tracks", "vias", "sheet_count", "net_count", "source_hashes_match",
              "pcb_hashes_agree", "functional_blocks"]
    writer.writerow(fields + [a+s for a in AXES for s in ("", "_action", "_evidence")])
    for r in rows:
        writer.writerow([" | ".join(r[f]) if isinstance(r[f], list) else r[f] for f in fields] +
                        [v for a in AXES for v in (r["status"][a]["state"], r["status"][a]["next_action"],
                                                  " | ".join(r["status"][a]["evidence"]))])
    publish(REPORT/"boards.csv", buffer.getvalue())
    counts = {a: Counter(r["status"][a]["state"] for r in rows) for a in AXES}
    checks = {"Matching original source sets": "source_hashes_match", "Nonempty BOM": "components",
              "Connector rows": "pins", "Schematic sheets": "sheet_count", "Nonempty layer plots": "plots",
              "Consistent CAD, routing and layer hash fields": "pcb_hashes_agree"}
    totals = {k: sum(bool(r[v]) for r in rows) for k, v in checks.items()}
    totals["Functional block pair available"] = sum(r["functional_blocks"] == "available" for r in rows)
    totals["Pilot guides"] = sum("atlas" in r["assets"] for r in rows)
    totals["Authored MCP functions"] = sum(r["function_source"] == "authored" for r in rows)
    totals["Original files checked"] = sum(r["source_files"] for r in rows)
    totals["Sheet annotations not applicable"] = sum(
        r["applicability"].get("sheet_annotations") == "not applicable" for r in rows)
    totals["Outline overlays not applicable"] = sum(
        r["applicability"].get("outline_overlay") == "not applicable" for r in rows)
    publish(REPORT/"summary.json", encode(dict(boards=len(rows), coverage=totals, status=counts))+"\n")
    lines = ["# Documentation survey", "", "[Atlas](../../navigation/atlas/README.md) · [CSV](boards.csv) · "
             "[Full evidence](boards.json) · [Counts](summary.json) · [Pilot contact sheet](contact.png)", "",
             f"{len(rows):,} boards. Verification is limited to the stated document or identity check. "
             "The survey cannot establish circuit correctness, manufacturability or human approval.", "",
             "| Area | "+" | ".join(STATES)+" |", "|---|"+"---:|"*len(STATES)]
    for a in AXES:
        lines.append(f"| {a} | "+" | ".join(f"{counts[a][s]:,}" for s in STATES)+" |")
    lines += ["", "Applicability is recorded separately for drawings that depend on a sheet or outline. "
              "A pending block pair can leave explanation missing or partial.", "", "## Evidence coverage", ""]
    lines += [f"- {k} — {n:,}" + ("" if k == "Original files checked" else " boards")
              for k, n in totals.items()]
    lines += ["", "## Exceptions to inspect first", ""]
    for r in rows:
        reasons = [a for a in ("identification", "mechanical") if r["status"][a]["state"] != "verified"]
        if not r["sheet_count"] or not r["pins"] or not r["pcb_hashes_agree"]:
            reasons.append("electrical")
        if reasons:
            lines.append(f"- [{md(r['title'])}](../../parts/{r['id']}/oomp_normalized/{STATUS}) — " +
                         " ".join(r["status"][a]["next_action"] for a in reasons))
    publish(REPORT/"README.md", "\n".join(lines)+"\n")


def browse(rows, field, title):
    groups = defaultdict(list)
    for row in rows:
        value = row[field]
        tags = value if isinstance(value, list) else [value]
        for tag in tags or ([] if field == "block_part_id" else ["Unresolved"]):
            groups[tag].append(row)
    index = [f"# {title}", "", "[Atlas](../README.md) · [Search](../index.html)", "",
             "Function provenance follows MCP. Interface, form and complexity are inferred. "
             "Manufacturer uses repository ownership. Component groups prefer matched IDs, then values or footprints.", ""]
    if not groups:
        index.append("Pending functional block part IDs.")
    batches, size = [], 0
    for name in sorted(groups, key=str.casefold):
        members = groups[name]
        for start in range(0, len(members), 400):
            subset = members[start:start+400]
            if not batches or size+len(subset) > 450:
                batches.append([])
                size = 0
            size += len(subset)
            anchor = f"group-{len(batches[-1])+1}"
            batches[-1].append((anchor, name, subset))
            more = ""
            if name != "Unresolved" and field in {"board_pattern","block_part_id","interface","connector_standard","form_factor","component_role"}:
                more = f" · [Definition and examples](../../../parts/{name}/README.md)"
            if field == "component" and name.startswith("electronic_") and name.replace("_","").isalnum():
                more = f" · [OOMP part](https://oom.lt/{name})"
            index.append(f"- [{md(name)}]({len(batches):03}.md#{anchor}) · {start+1}–{start+len(subset)} of {len(members)}"+more)
    for i, batch in enumerate(batches, 1):
        lines = [f"# {title}", "", "[All groups](README.md) · [Atlas](../README.md)", "",
                 "Interface, form and complexity are inferred. Manufacturer is the repository owner.", ""]
        for anchor, name, subset in batch:
            lines += [f'<a id="{anchor}"></a>', "", f"## {md(name)}", "",
                      "| Board | Owner | Revision | Parts | Pads | Bounds (mm) | Function source |",
                      "|---|---|---|---:|---:|---|"]
            for r in subset:
                bounds = f"{r['width']:.2f} × {r['height']:.2f}" if r["width"] and r["height"] else "?"
                lines.append(f"| [{md(r['title'])}](../../../parts/{r['id']}/README.md) | {md(r['manufacturer'])} | "
                             f"{md(r['revision'])} | {r['components']} | {r['pins']} | {bounds} | {r['function_source']} |")
            lines.append("")
        publish(NAV/field/f"{i:03}.md", "\n".join(lines))
    publish(NAV/field/"README.md", "\n".join(index)+"\n")
    return len(groups)


def catalogue(rows):
    rows = sorted(rows, key=lambda r: (r["title"].casefold(), r["id"]))
    lines = ["# OOMP board atlas", "", f"[Search and compare {len(rows):,} boards offline](index.html) · "
             "[Documentation coverage](../../report/board_atlas/README.md) · [Terra guide](../../boards/board_atlas/README.md)",
             "", "Open index.html in a local checkout. Search includes component IDs and board revisions. "
             "Manufacturer uses the source owner. Function tags retain MCP provenance. Interfaces, complexity and form factors are inferred.",
             "", "## Browse by design question", "",
             "| Question | Part family | Example |","|---|---|---|",
             "| What kind of board is this? | [Board pattern](../board_pattern/README.md) | [I²C sensor breakout](../../parts/board_pattern_sensor_breakout_i2c/README.md) |",
             "| Which circuit does the work? | [Functional block](../functional_block/README.md) | [Linear regulator](../../parts/functional_block_power_supply_linear_regulator/README.md) |",
             "| How does it communicate? | [Interface](../interface/README.md) | [I²C](../../parts/interface_digital_i2c/README.md) |",
             "| Which footprint does it fit? | [Form factor](../form_factor/README.md) | [Arduino Uno](../../parts/form_factor_arduino_uno/README.md) |",
             "| How are the contacts arranged? | [Connector standard](../connector_standard/README.md) | [Qwiic](../../parts/connector_standard_i2c_qwiic/README.md) |",
             "| Why is this component here? | [Component role](../component_role/README.md) | [Input bypass](../../parts/component_role_power_supply_input_bypass_capacitor/README.md) |",
             "", "[![Examples of the four part families](../../report/board_atlas/categories.png)](../../report/board_atlas/categories.png)",
             "", "## Board lists and filters", ""]
    for field, label in zip(FIELDS, LABELS):
        n = browse(rows, field, label)
        lines.append(f"- [{label}]({field}/README.md) · {n:,} groups")
    lines += ["", "## Drawing pilot", "", "[All pages](../../report/board_atlas/contact.png)", "",
              "| Guide | Board | Evidence |", "|---|---|---|"]
    terms = {e["id"]: e["_terms"] for e in json.loads(INDEX.read_bytes())["boards"]}
    public = []
    for r in rows:
        assets = r["assets"]
        path = "../../parts/"+r["id"]+"/"
        if "atlas" in assets:
            folder = path+"oomp_normalized/presentation/atlas/"
            lines.append(f"| [![Guide]({folder}thumb.png)]({folder}guide.pdf) | [{md(r['title'])}]({path}README.md) | "
                         f"[Pad matches]({folder}evidence.json) |")
        item = {k: r[k] for k in (*FIELDS, "id", "title", "revision", "width", "height", "function_source",
                                   "components", "pins", "layers", "vias")}
        item["values"] = [v for v in terms[r["id"]] if ":" not in v and not v.startswith("electronic_")]
        item["assets"] = dict(assets, status=STATUS)
        public.append(item)
    publish(NAV/"README.md", "\n".join(lines)+"\n")
    template = Path(__file__).with_name("catalogue.html").read_text("utf8")
    publish(NAV/"index.html", template.replace("__DATA__", encode(public).replace("<", "\\u003c")))
