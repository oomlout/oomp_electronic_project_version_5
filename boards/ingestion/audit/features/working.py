"""Compare published purchases and contacts to the actual matched PCB footprints."""
from argparse import ArgumentParser
from collections import Counter
import csv
from hashlib import sha256
import json
import re

from boards.cad.features.working import sew_contact
from boards.cad.connectors.pi.working import layout, pad_side
from kicad_agents.oomp_matching_agent import board_feature_reason, component_fields


def differences(components, matches, bom, pins, overrides):
    bought = Counter(row["reference"] for row in bom)
    contacts = Counter((r["reference"],r["pin"],r["net"]) for r in pins)
    faces = Counter((r["reference"],r["pin"],r["net"],r.get("side")) for r in pins)
    surface = Counter()
    headers = Counter()
    issues = []
    for component in components:
        ref, fp = component["reference"], component.get("pcb")
        if not fp:
            continue
        match = matches.get(ref,{})
        feature = board_feature_reason(component_fields(component),fp)
        if bought[ref] and (feature or match.get("status")=="not_applicable"):
            issues.append(f"{ref} in BOM: {feature or 'marked not applicable'}")
        marks = layout(fp)
        for pad in fp.get("pads", []):
            number = pad.get("number")
            if not number:
                continue
            key = (ref, number, pad.get("net") or "")
            if (marks is not None and number not in marks
                    and overrides.get(ref,{}).get("include") is not False):
                headers[key] += 1
            if (contacts[key] and pad.get("type")=="smd" and
                    len(set(pad.get("layers") or ()) & {"F.Cu","B.Cu"})==1):
                surface[(*key,pad_side(fp,pad))] += 1
        if sew_contact(fp) and overrides.get(ref,{}).get("include") is not False:
            pad, = fp["pads"]
            if contacts[ref,pad["number"],pad.get("net") or ""]!=1:
                issues.append(f"{ref} plated contact missing, duplicated or on the wrong net")
    for ref,number,net in headers-contacts:
        issues.append(f"{ref}.{number} missing host contact on {net or 'unnamed net'}")
    for ref,number,net,side in surface-faces:
        issues.append(f"{ref}.{number} needs {side} surface contact on {net or 'unnamed net'}")
    return issues


def rows(path):
    with path.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))


def check(key,revision):
    from action_run_normalized_eagle import matched_analysis
    from boards.ingestion.publish.working import ROOT, verified_input
    if not re.fullmatch("oomp_project_github_[a-z0-9_]+",key):
        raise ValueError("Unexpected board ID")
    _, config = verified_input(key,revision)
    board = ROOT/"parts"/key
    norm = board/"oomp_normalized"
    matches = json.loads((norm/"oomp/matches.json").read_bytes())
    project = matched_analysis(board,norm/"original_converted",matches)
    raw = project.read_bytes()
    if sha256(raw).hexdigest()!=matches.get("analysis_sha256"):
        raise ValueError("Missing or changed analysis hash")
    media = norm/"presentation"
    components = json.loads(raw)["components"]
    issues = differences(components,matches["references"],rows(media/"bom.csv"),
                         rows(media/"pinout.csv"),config.get("connector_overrides") or {})
    return len(components),issues


def main():
    from boards.ingestion.publish.working import completed
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("ids",nargs="*",help="Defaults to every completed board in the local ingestion log")
    args = parser.parse_args()
    ready = completed()
    keys = list(dict.fromkeys(args.ids or ready))
    counts = Counter()
    issues = {}
    for key in keys:
        if key not in ready:
            issues[key] = ["No completed reference package"]
            continue
        try:
            size, problems = check(key,ready[key])
            counts["checked"] += 1
            counts["records"] += size
            if problems:
                issues[key] = problems
        except (OSError,KeyError,TypeError,ValueError) as exc:
            issues[key] = [str(exc)]
    print(json.dumps(dict(summary=dict(counts),issues=issues),indent=2))
    return int(bool(issues))


if __name__=="__main__":
    raise SystemExit(main())
