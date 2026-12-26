"""Read a live ingestion snapshot without opening the component library or CAD."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / "data_not_in_git/ingestion_swarm"
QUEUE = ROOT / "report/adafruit_sparkfun_pcb_projects_last_updated.yaml"


def events(path):
    if not path.is_file():
        return
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            # An active worker can be part way through writing its last record.
            if line.endswith("\n") and line.strip():
                yield json.loads(line)


def snapshot(state=STATE, queue=QUEUE):
    statuses = Counter(re.findall(r'^    status: "([^"]+)"', queue.read_text(encoding="utf8"), re.M))
    imports = list(events(state / "imports.jsonl"))
    finished = [row for row in imports if row["stage"] == "finished" and row["exit_code"] == 0]
    sources, acquired, progress, references, layers, products = {}, {}, {}, {}, {}, {}
    pin_counts = {}
    for row in events(state / "source_intake.jsonl"):
        key = row.get("id") or (row["packet"] + "/" + row["design"])
        sources[key] = row
        if row.get("product"):
            products[key] = row["product"]
        if row["status"] == "acquired":
            acquired[key] = row["commit"]
    for row in events(state / "product_reviews.jsonl"):
        if (row.get("verified") is True and row.get("product",{}).get("project_products")
                and row.get("commit") and acquired.get(row["id"]) == row["commit"]):
            products[row["id"]] = {"reason": "reviewed and attached"}
    for row in events(state / "builds.jsonl"):
        key = row["id"]
        if row["status"] == "building":
            references.pop(key, None)
            layers.pop(key, None)
            pin_counts.pop(key, None)
        elif row["status"] == "reference_checked":
            references[key] = row["report"]["status"]
            pin_counts[key] = row["report"].get("pins")
        elif row["status"] == "layers_checked":
            layers[key] = row["layers"]
        progress[key] = row
    done = [r for r in progress.values() if r["status"] == "assets_checked"]
    # A saved-CAD repair can replace the table without a fresh conversion or
    # match. Only consider verified receipts newer than the last full check.
    for review in events(state/"pinout_reviews.jsonl"):
        key = review["id"]
        previous = progress.get(key,{})
        if (review.get("verified") is True and review.get("commit")
                and acquired.get(key)==review["commit"] and previous.get("status")=="assets_checked"
                and previous.get("time") and review.get("time","")>previous["time"]):
            pin_counts[key] = review["pins"]
    for item in done:
        if ("physical_components" in item or
                not re.fullmatch("oomp_project_github_[a-z0-9_]+",item["id"])):
            continue
        # Older runs saved only component totals. Use the published physical BOM
        # for its matching count so mounting holes don't inflate coverage.
        bom = ROOT/"parts"/item["id"]/"oomp_normalized/presentation/bom.csv"
        if bom.is_file():
            with bom.open(encoding="utf-8-sig",newline="") as f:
                reader = csv.DictReader(f)
                if "status" in (reader.fieldnames or []):
                    counts = Counter(r["status"] for r in reader)
                    item.update(physical_components=sum(counts.values()), matched=counts["matched"])
    warnings = {k: v["warnings"] for k, v in sources.items() if v.get("warnings")}
    failures = {stage: {k: r["error"] for k, r in records.items() if r["status"] == "error"}
                for stage, records in [("sources", sources), ("builds", progress)]}
    for result in done:
        key = result["id"]
        cad = result.get("cad",references.get(key))
        if cad and cad != "ready":
            failures["builds"][key] = f"Incomplete reference package ({cad})"
    last = imports[-1] if imports else {}
    return dict(as_of=datetime.now(timezone.utc).isoformat(), repositories=dict(statuses),
                imports_passed=len(finished), last_import_event=last,
                new_sources=len(acquired), waiting_for_build=len(acquired.keys() - progress.keys()),
                products=dict(Counter(p.get("action",p["reason"]) for p in products.values())),
                last_build_stages=dict(Counter(r["status"] for r in progress.values())),
                empty_pinouts=sorted(r["id"] for r in done if pin_counts.get(r["id"]) == 0),
                references=dict(Counter(references.values())), layer_sets=len(layers),
                layer_images=sum(layers.values()), schematics=dict(Counter(r["schematic"] for r in done)),
                full_packages_audited=sum("checks" in r for r in done),
                component_reports=sum("physical_components" in r for r in done),
                components=sum(r.get("physical_components",0) for r in done),
                matches=sum(r.get("matched",0) for r in done),
                studio_images_present=sum(bool(r.get("studio")) for r in done),
                export_manifests_present=sum(bool(r.get("exports")) for r in done),
                errors=failures, warnings=warnings)


def check_sources():
    """Recheck the acquired files, folder identities and Git revisions in this run."""
    from boards.ingestion.publish.working import candidates, verified_input
    from boards.ingestion.sources.working import packets, find_definition, read
    known, issues, counts = {}, {}, Counter()
    layouts = {}
    for packet in packets():
        result = read(packet)
        counts["repository_packets"] += 1
        for row in result["boards_added"]:
            try:
                key = find_definition(result,row).parent.name
                if key in known:
                    issues[key] = "Repeated board addition"
                known[key] = result["commit"]
            except Exception as exc:
                issues[str(packet)] = str(exc)
    receipts = dict(candidates())
    for key, revision in receipts.items():
        try:
            if not re.fullmatch("oomp_project_github_[a-z0-9_]+",key):
                raise ValueError("Invalid ID")
            if known.get(key)!=revision:
                raise ValueError("Missing or inconsistent import packet")
            path, data = verified_input(key,revision)
            files = data["source"]["files"]
            manifest = read(path.parent/"original/source_manifest.yaml")
            pcb, = [entry for entry in manifest["files"]
                    if entry["path"] in ("working.brd","working.kicad_pcb")]
            layouts.setdefault(pcb["sha256"],[]).append(key)
            counts["verified"] += 1
            counts["files"] += len(files)
            counts[data["source"]["format"]] += 1
            counts["with_product"] += bool(data.get("project_products"))
            counts["with_readme"] += any(f.casefold().startswith("readme") for f in files)
            counts["with_license_file"] += any(f.casefold().startswith(("licence","license","copying")) for f in files)
        except Exception as exc:
            issues[key] = str(exc)
    counts["distinct_pcb_hashes"] = len(layouts)
    duplicates = {digest: sorted(keys) for digest,keys in layouts.items() if len(keys)>1}
    return dict(summary=dict(counts), issues=issues, identical_pcbs=duplicates,
                awaiting_receipt=sorted(known.keys()-receipts.keys()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--verify-sources",action="store_true",help="Hash saved originals and check against import receipts")
    parser.add_argument("--verify-pinouts",action="store_true",help="Check published CSVs against CAD and connector overrides")
    args = parser.parse_args()
    report = snapshot()
    if args.verify_sources:
        report["source_audit"] = check_sources()
    if args.verify_pinouts:
        from boards.ingestion.audit.pinouts.working import audit
        from boards.ingestion.publish.working import completed
        report["pinout_audit"] = audit(ROOT, completed())
    failed = any(report.get(section,{}).get("issues") for section in ("source_audit","pinout_audit"))
    if args.json:
        print(json.dumps(report, indent=2))
        return int(failed)
    last = report.pop("last_import_event")
    print("Last importer event", last.get("timestamp"), last.get("stage"), last.get("exit_code", ""))
    if last.get("exit_code"):
        print(last["packet_root"], last.get("stdout"), last.get("stderr"))
    for name, value in report.items():
        print(name.replace("_", " "), value)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
