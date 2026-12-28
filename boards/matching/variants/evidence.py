"""Replay the original recommendations on hash-verified, local board evidence."""

import hashlib
import json
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import yaml

from project_config import ROOT

SOURCE = ROOT / "report/oomp_electronic_component_candidates.yaml"
CACHE = ROOT / "data_not_in_git/switch_review"
FAMILIES = ("KMR2", "EVQ-Q2", "AYZ0202", "RKB2", "EG1390")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def extract(job):
    name, wanted = job
    board = ROOT / "parts" / name
    source = ROOT / "config/part_details" / name / "original"
    manifest = yaml.load(
        (source / "source_manifest.yaml").read_bytes(), Loader=yaml.CSafeLoader
    )
    files = {f["path"]: f["sha256"] for f in manifest["files"]}
    for file, digest in files.items():
        check(sha((source / file).read_bytes()) == digest, (name, file))
    norm = board / "oomp_normalized"
    match = json.loads((norm / "oomp/matches.json").read_bytes())
    pcb_digest = sha((norm / "original_converted/working.kicad_pcb").read_bytes())
    check(match.get("pcb_sha256") == pcb_digest, name)
    saved = match.get("analysis_sha256")
    check(saved, name)
    # One workbook can supply several independent sets of review references.
    refs = sha(json.dumps(sorted(wanted)).encode())[:16]
    cached = CACHE / (saved + "_" + refs + ".json")
    legacy = CACHE / (saved + ".json")
    if (
        not cached.exists()
        and legacy.exists()
        and set(json.loads(legacy.read_bytes())) == set(wanted)
    ):
        cached = legacy
    if not cached.exists():
        from action_run_normalized_eagle import matched_analysis

        raw = matched_analysis(board, norm / "original_converted", match).read_bytes()
        check(sha(raw) == saved, name)
        data = {
            v["reference"]: v
            for v in json.loads(raw)["components"]
            if v["reference"] in wanted
        }
    else:
        raw = cached.read_bytes()
        data = json.loads(raw)
        check(sha(raw) == cached.with_suffix(".sha256").read_text(), cached)
    check(set(data) == set(wanted), name)
    for ref, v in data.items():
        check(v["oomp"] == match["references"][ref], (name, ref))
    if not cached.exists():
        raw = json.dumps(data, separators=(",", ":")).encode()
        cached.write_bytes(raw)
        cached.with_suffix(".sha256").write_text(sha(raw))
    return [
        {
            "board": name,
            "reference": ref,
            "family": wanted[ref],
            "component": data[ref],
            "sources": files,
            "pcb_sha256": pcb_digest,
            "analysis_sha256": saved,
        }
        for ref in wanted
    ]


def load(families=FAMILIES):
    CACHE.mkdir(parents=True, exist_ok=True)
    jobs = defaultdict(dict)
    records = yaml.load(SOURCE.read_bytes(), Loader=yaml.CSafeLoader)["components"]
    for part in records:
        if part["component"] in families:
            for name, refs in part["where_used"].items():
                for ref in refs:
                    check(ref not in jobs[name], (name, ref))
                    jobs[name][ref] = part["component"]
    with ThreadPoolExecutor(6) as pool:
        return [v for group in pool.map(extract, sorted(jobs.items())) for v in group]
