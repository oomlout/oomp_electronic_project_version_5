"""Build switch evidence and comparison graphics without changing any board."""

import argparse
import csv
import io
import os
import tempfile
from collections import Counter, defaultdict

import yaml

from kicad_agents.oomp_matching_agent import (
    OompPartIndex,
    _first_schematic_unit,
    component_fields,
    match_component,
)
from project_config import COMPONENT_PARTS, ROOT

from .drawing import diagram, sheet
from .evidence import FAMILIES, check, load
from .working import LIMITS, PACKAGES, POLICY, evidence_unit, layout, verified

OUT = ROOT / "report/variant_review"


def evaluate(items, index):
    results = []
    for row in items:
        row = row.copy()
        v = row.pop("component")
        f = component_fields(v)
        unit = evidence_unit(
            row["family"], _first_schematic_unit(v), v["schematic"]["units"]
        )
        result = match_component(index, v)
        dec = result.get("variant_review")
        target = POLICY[row["family"]]["oomp_id"]
        check(
            dec and result["proposed_oomp_id"] == target,
            (row["board"], row["reference"], result),
        )
        check((dec["decision"] == "family") == result["accepted"], result)
        if result["accepted"] and dec["footprint"] == "probable":
            check(
                result["identity_scope"] == "generic_family"
                and not dec["order_confirmed"],
                result,
            )
        results.append(
            dict(
                **row,
                **dec,
                oomp_id=target,
                footprint_name=f["footprint"],
                value=f["value"],
                symbol=f["library_id"],
                side=v["pcb"]["side"],
                pads=layout(v["pcb"]),
                pins={
                    p["number"]: {"name": p["name"], "net": p.get("net")}
                    for p in unit.get("pins", [])
                },
                comparison=v["connectivity_cross_check"].get("comparisons", []),
            )
        )
    return results


def group(items, key):
    groups = defaultdict(list)
    for item in items:
        groups[item[key]].append(item)
    return sorted(groups.items(), key=lambda pair: (-len(pair[1]), pair[0]))


def packet(files, base, spec, title, members):
    wiring = group(members, "wiring")
    notes = [
        "# " + title,
        "",
        "[All layouts](../../README.md) · [Evidence](working.yaml) · [Decisions](decision.yaml)",
        "",
        f"Drawing source · {spec['source']}, page {spec['page']} of parts/{spec['oomp_id']}/data/datasheet.pdf in the electronics checkout.",
        "",
        "Each drawing illustrates one example of a wiring group. The evidence file gives the pins and nets for every reference. A dash means no schematic net name was available.",
    ]
    for code, examples in wiring:
        examples.sort(
            key=lambda x: ("conflict", "review", "family").index(x["decision"])
        )
        picture = f"wiring_{code}.png"
        files[f"{base}/{picture}"] = diagram(examples[0], spec)
        notes += [
            "",
            f"## Wiring group {code}",
            "",
            f"![PCB and schematic comparison]({picture})",
            "",
            "| Board and reference | Result | Evidence |",
            "|---|---|---|",
        ]
        for x in examples:
            project = x["board"]
            notes.append(
                f"| [{project.removeprefix('oomp_project_github_')} · {x['reference']}](../../../../parts/{project}/README.md) | {x['decision']} | {x['reason']} |"
            )
    files[base + "/README.md"] = "\n".join(notes) + "\n"
    files[base + "/working.yaml"] = yaml.safe_dump(
        {"reference": spec, "placements": members},
        sort_keys=False,
        allow_unicode=True,
        width=130,
    )
    fields = [
        "board",
        "reference",
        "wiring",
        "decision",
        "contacts",
        "footprint",
        "deviations",
        "order_confirmed",
        "reason",
    ]
    files[base + "/decision.yaml"] = yaml.safe_dump(
        {
            "generated": True,
            "policy": "config/component_matching/switch/working.yaml",
            "decisions": [{k: x[k] for k in fields} for x in members],
        },
        sort_keys=False,
        width=130,
    )
    return len(wiring)


def placement_csv(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(
        stream,
        [
            "family",
            "board",
            "reference",
            "footprint_name",
            "value",
            "geometry",
            "wiring",
            "contacts",
            "footprint",
            "decision",
            "reason",
            "oomp_id",
            "side",
            "x_mm",
            "y_mm",
            "w_percent",
            "h_percent",
            "order_confirmed",
            "pcb_sha256",
            "analysis_sha256",
        ],
        extrasaction="ignore",
        lineterminator="\n",
    )
    writer.writeheader()
    for row in rows:
        writer.writerow({**row, **row["deviations"]})
    return stream.getvalue()


def render(results):
    files = {}
    groups = []
    packages = [x for x in results if x["family"] in PACKAGES]
    overall = Counter(r["decision"] for r in results)
    probable = sum(
        r["decision"] == "family" and r["footprint"] == "probable" for r in results
    )
    headings = [
        "# Component variant review",
        "",
        f"Checked {len(results)} placements across {len({r['board'] for r in results})} boards. {overall['family']} qualify for family matching, including {probable} with probable geometry. {overall['review']} need more evidence and {overall['conflict']} have net disagreements.",
        "",
        f"Probable geometry allows up to {LIMITS['max_center_offset_mm']:.2f} mm per pad centre on each local axis and {LIMITS['max_dimension_change_percent']}% per pad dimension. The CSVs show the largest absolute differences across all signal pads. Wiring, pin order, front-side placement and catalogue evidence must also pass.",
        "",
        "These matches identify a representative family. Check the order code and mechanical fit before selecting a part.",
        "",
        "## Connectors, diodes and ICs",
        "",
        "[Package results](packages.csv) · [Reference dimensions and hashes](../../config/component_matching/variants/working.yaml)",
        "",
        "| Family | Placements | Family matches | Review | Net conflicts | Largest offset (mm) | Largest dimension change |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for family, rows in group(packages, "family"):
        totals = Counter(r["decision"] for r in rows)
        offsets = max(r["deviations"][k] for r in rows for k in ("x_mm", "y_mm"))
        size = max(r["deviations"][k] for r in rows for k in ("w_percent", "h_percent"))
        headings.append(
            f"| [{family}](https://oom.lt/{POLICY[family]['oomp_id']}) | {len(rows)} | {totals['family']} | {totals['review']} | {totals['conflict']} | {offsets:g} | {size:.1f}% |"
        )
    files["packages.csv"] = placement_csv(packages)
    results = [x for x in results if x["family"] in FAMILIES]
    counts = Counter(r["decision"] for r in results)
    headings += [
        "",
        "Only the alternate MBR0540 and NSR0320 footprints enter this review. USB measurements cover the five signal contacts. The shell pattern is checked separately. Board edge clearance and mechanical fit remain unverified.",
        "",
        "## Switches",
        "",
        "![Measured copper and recommended lands](contact_sheet.png)",
        "",
        "[Placement results](placements.csv) · [Review guide](../../boards/matching/variants/AGENTS.md) · [Matching policy](../../config/component_matching/switch/working.yaml)",
        "",
        f"The pilot checks {len(results)} placements on {len({r['board'] for r in results})} boards. Of these, {counts['family']} qualify for a family match, {counts['review']} need more evidence and {counts['conflict']} have net disagreements. The {len(group(results, 'geometry'))} measured layouts form {len(group(results, 'wiring'))} wiring groups.",
        "",
        "Grey circles show the non-plated pad envelope. AYZ0202 locating drills are 0.85 mm. EG1390 allows 0.9 ± 0.1 mm. EVQ-Q2 uses a 1.0 mm minimum land width.",
        "",
        "Family matches identify a representative switch. Confirm the fitted order, force, height and ratings before purchase.",
        "",
        "| Family | Placements | Layouts | Wiring groups | Family matches | Review | Net conflicts |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    details = []
    conflicts = [
        "",
        "## Net disagreements",
        "",
        "Check aliases, reused symbols and terminal numbering before inferring a wiring fault.",
        "",
    ]
    ordered = []
    for family in FAMILIES:
        spec = POLICY[family]
        folder = family.lower().replace("-", "_")
        records = [x for x in results if x["family"] == family]
        layouts = group(records, "geometry")
        packet_rows = []
        groups.append((family, spec, packet_rows))
        totals = Counter(x["decision"] for x in records)
        headings.append(
            f"| [{family}](#{folder}) | {len(records)} | {len(layouts)} | {len(group(records, 'wiring'))} | {totals['family']} | {totals['review']} | {totals['conflict']} |"
        )
        details += [
            "",
            f'<a id="{folder}"></a>',
            f"## {family}",
            "",
            f"[{spec['order']}](https://oom.lt/{spec['oomp_id']}) · {spec['source']} · PDF page {spec['page']}",
            "",
            "| Layout | Placements | Wiring groups | Drawing comparison | Family matches |",
            "|---|---:|---:|---|---:|",
        ]
        for j, (geom, members) in enumerate(layouts, 1):
            base = f"{folder}/{geom}"
            first = members[0]
            count = sum(x["decision"] == "family" for x in members)
            packet_rows.append(
                {
                    "count": len(members),
                    "matched": count,
                    "pads": first["pads"],
                    "land": first["footprint"],
                }
            )
            n = packet(files, base, spec, f"{family} · layout {j:02}", members)
            details.append(
                f"| [{j:02} · {first['footprint_name']}]({base}/README.md) | {len(members)} | {n} | {first['footprint']} | {count} |"
            )
            ordered.extend(members)
            for x in members:
                if x["decision"] == "conflict":
                    bad = [
                        f"{v['pin_or_pad_number']} · {', '.join(v['schematic_nets'])} → {', '.join(v['pcb_nets'])}"
                        for v in x["comparison"]
                        if v["status"] == "disagree"
                    ]
                    conflicts.append(
                        f"- [{x['board'].removeprefix('oomp_project_github_')} · {x['reference']}]({base}/README.md) · "
                        + (", ".join(bad) or "Check common contact nets")
                    )
    files["README.md"] = "\n".join(headings + conflicts + details) + "\n"
    files["placements.csv"] = placement_csv(ordered)
    files["contact_sheet.png"] = sheet(groups)
    return files


def run(check_only=False):
    for spec in POLICY.values():
        check(verified(COMPONENT_PARTS / spec["oomp_id"]), spec["order"])
    items = [
        row
        for row in load(POLICY)
        if row["family"] in FAMILIES
        or row["component"]["pcb"]["library_id"].split(":")[-1].upper()
        in PACKAGES[row["family"]]["footprints"]
    ]
    records = evaluate(items, OompPartIndex(COMPONENT_PARTS))
    files = render(records)
    changed = 0
    for name, content in files.items():
        path = OUT / name
        raw = content.encode("utf8") if isinstance(content, str) else content
        if path.exists() and path.read_bytes() == raw:
            continue
        check(not check_only, f"Out of date {path}")
        path.parent.mkdir(exist_ok=True, parents=True)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            f.write(raw)
        os.replace(f.name, path)
        changed += 1
    print(
        len(records),
        "placements",
        len({x["board"] for x in records}),
        "boards",
        Counter(x["decision"] for x in records),
        len(files),
        "files",
        changed,
        "changed",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    run(parser.parse_args().check)
