"""Reconcile one reviewed TODO repository that already has current board IDs."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
from urllib.parse import quote
from urllib.request import urlopen
from uuid import uuid4

from boards.definitions.working import definition_files, identifier, read
from boards.ingestion.sources.working import STATE, verify
from kicad_agents.project_import_helpers import (
    DEFAULT_PROJECT_DATA, DEFAULT_QUEUE, build_project_record, find_queue_repository,
    mark_queue_added, run_timestamp, write_new_boards, write_yaml,
)
from kicad_agents.work_queue import queue_lock


def check_existing(path, record, item, inspection):
    folder = path.parent / "original"
    manifest = read(folder / "source_manifest.yaml")
    verify(folder, manifest)
    files = {row["path"] for row in manifest["files"]}
    if (identifier(record) != path.parent.name or record["source"]["format"] != item["source_format"]
            or record.get("project_source_format","kicad") != item["source_format"]
            or manifest["format"] != item["source_format"]
            or manifest["upstream_design"] != item["project_file_path"]
            or set(record["source"]["files"]) != files):
        raise ValueError(f"Check existing definition and source manifest: {path}")
    evidence = []
    for extension in item["project_file_extensions"]:
        filename = "working" + extension
        if filename not in files or "/" in extension or "\\" in extension:
            raise ValueError(f"Missing declared source {filename}")
        name = item.get("project_source_paths",{}).get(extension,item["project_file_path"] + extension)
        url = f"https://raw.githubusercontent.com/{inspection['repository']}/{inspection['commit']}/{quote(name)}"
        with urlopen(url, timeout=45) as response:
            remote = response.read()
        disk = (folder / filename).read_bytes()
        match = "identical"
        if disk != remote:
            if disk.replace(b"\r\n", b"\n") != remote.replace(b"\r\n", b"\n"):
                raise ValueError(f"Upstream differs from preserved CAD: {name}")
            match = "line_endings_only"
        evidence.append(dict(name=name, comparison=match, upstream_sha256=sha256(remote).hexdigest(),
                             local_sha256=sha256(disk).hexdigest()))
    return dict(id=path.parent.name, path=item["path"], files=evidence)


def reconcile(inspection, expected_new, *, queue=DEFAULT_QUEUE, config=DEFAULT_PROJECT_DATA, state=STATE):
    name = inspection["repository"]
    entry = find_queue_repository(queue, name)
    if (entry["status"] != "TODO" or inspection["ingestion_status"] != "ready"
            or inspection["review_required"] or inspection["ambiguous"]
            or inspection["excluded_boards"] or not re.fullmatch(r"[0-9a-f]{40}", inspection["commit"])
            or inspection["url"] != entry["url"] or inspection["default_branch"] != entry["default_branch"]):
        raise ValueError("Expected a matching, unambiguous inspection of a pending repository")
    selected = inspection["selected_boards"]
    by_path = {b["project_file_path"]: b for b in selected}
    if len(by_path) != inspection["board_file_count"] or any(b["auxiliary_words"] for b in selected):
        raise ValueError("Review duplicate, excluded or auxiliary designs manually")
    existing = {}
    for path in definition_files(config):
        record = read(path)
        repo = f"{record.get('project_github_user')}/{record.get('project_github_repository')}"
        if repo.casefold() != name.casefold() or record.get("project_version") != "current":
            continue
        stem = record["project_file_path"]
        if stem in existing or stem not in by_path:
            raise ValueError(f"Ambiguous or renamed existing design: {stem}")
        existing[stem] = (path, record)
    additions = [b for b in selected if b["project_file_path"] not in existing]
    if not existing or {b["path"] for b in additions} != set(expected_new):
        raise ValueError("Expected additions do not match missing paths in the reviewed repository")
    checked = [check_existing(path, record, by_path[stem], inspection)
               for stem, (path, record) in existing.items()]
    if any(read(path) != record for path, record in existing.values()):
        raise ValueError("Existing definition changed during reconciliation")
    packet = state / "serialized_imports" / uuid4().hex / "reconciled"
    write_yaml(packet / "inspection.yaml", inspection)
    write_yaml(packet / "verified_existing.yaml", {"boards":checked})
    destination = None
    if additions:
        project = build_project_record(entry, additions)
        destination = str(write_new_boards(name.split("/")[0], project, config))
    result = dict(repository=name, commit=inspection["commit"], definition_file=destination,
                  boards_added=[dict(board=b["board"],path=b["path"],format=b["source_format"])
                                for b in additions], boards_verified=checked,
                  boards_excluded=[], completed_at=run_timestamp())
    mark_queue_added(queue, name)
    return write_yaml(packet / "result.yaml", result)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--inspection",type=Path,required=True)
    approved = parser.add_mutually_exclusive_group(required=True)
    approved.add_argument("--add",action="append",help="Exact reviewed missing board path, repeatable")
    approved.add_argument("--verify-only",action="store_true",help="Require coverage of every upstream design")
    args = parser.parse_args()
    with queue_lock(STATE / "reconciliation"):
        print(reconcile(read(args.inspection), args.add or []))


if __name__ == "__main__":
    main()
