"""Stage one reviewed source pair outside the live catalogue. No checkout or publish."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from tempfile import TemporaryDirectory
import time
from urllib.parse import quote
from urllib.request import urlopen

from boards.definitions.working import identifier, read, save, update_inputs
from boards.definitions.sources.working import checked, materialize
from boards.ingestion.sources.working import verify
from kicad_agents.project_import_helpers import (
    _candidate, _assign_board_names, build_project_record, write_new_boards,
)
from kicad_agents.project_git_action import referenced_sheets
from kicad_agents.work_queue import queue_lock
from project_config import ROOT

STAGE = ROOT / "data_not_in_git/next_catalogue"
LIMIT = 16_000_000


def relative(name):
    path = PurePosixPath(name)
    if (not name or path.is_absolute() or ".." in path.parts or str(path) != name
            or re.search(r'[\\:\x00-\x1f]', name)):
        raise ValueError(f"Unsafe source name {name!r}")
    return path


def source_map(row):
    repo, revision = row["repository"], row["revision_sha"]
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("Expected an owner/repository and full commit")
    relative(repo)
    pcb = relative(row["pcb_path"])
    eagle = pcb.suffix == ".brd"
    sheet = pcb.with_suffix(".sch" if eagle else ".kicad_sch")
    if pcb.suffix not in {".brd", ".kicad_pcb"} or str(sheet) != row["schematic_path"]:
        raise ValueError("Review legacy or differently named sheets separately")
    paths = {str(pcb): "working"+pcb.suffix, str(sheet): "working"+sheet.suffix}
    if row.get("project_path"):
        project = pcb.with_suffix(".kicad_pro")
        if eagle or str(project) != row["project_path"]:
            raise ValueError("Project does not match layout")
        paths[str(project)] = "working.kicad_pro"
    for name in row.get("extra_sheets", []):
        sub = relative(name).relative_to(pcb.parent)
        if sub.suffix != ".kicad_sch" or eagle:
            raise ValueError("Invalid child sheet")
        paths[name] = str(sub)
    for i, name in enumerate(row.get("notices", [])):
        doc = relative(name)
        if not re.fullmatch(r"(?:license|licence|copying|notice|readme)(?:\.(?:md|txt|rst))?", doc.name, re.I):
            raise ValueError("Unexpected licence path")
        paths[name] = f"upstream/{i+1}-{doc.name}"
    if (len(paths) > 64 or len(set(n.lower() for n in paths.values())) != len(paths)
            or paths[str(sheet)] != "working"+sheet.suffix):
        raise ValueError("Review excessive or colliding paths")
    return {name: (local, f"https://raw.githubusercontent.com/{repo}/{revision}/{quote(name)}")
            for name,local in paths.items()}


def payload(row, cache=None):
    hashes = {row[k+"_path"]:row[k+"_sha256"] for k in ("pcb","schematic")}
    for item in row.get("source_files", []):
        if item.get("sha256") and hashes.setdefault(item["path"], item["sha256"]) != item["sha256"]:
            raise ValueError("Conflicting packet hashes")
    total = 0
    for name, (local,url) in source_map(row).items():
        if cache:
            path = checked(cache, name)
            with path.open("rb") as stream:
                raw = stream.read(LIMIT+1)
        else:
            with urlopen(url, timeout=35) as stream:
                raw = stream.read(LIMIT+1)
        total += len(raw)
        if not raw or len(raw)>LIMIT or total>4*LIMIT:
            raise ValueError("Review file size " + name)
        digest = hashlib.sha256(raw).hexdigest()
        if name in hashes and digest != hashes[name]:
            raise ValueError("Changed source " + name)
        ext = PurePosixPath(name).suffix
        header = {".brd": b"<eagle", ".sch": b"<eagle", ".kicad_sch": b"(kicad_sch",
                  ".kicad_pcb": b"(kicad_pcb", ".kicad_pro": b"{"}.get(ext)
        if header and header not in raw[:4096]:
            raise ValueError("Unexpected file type " + name)
        yield raw, dict(path=local, source_url=url, sha256=digest)


def stage(row, cache=None, base=STAGE):
    if row.get("hold"):
        raise ValueError(row["hold"])
    repo = row["repository"]
    mapping = source_map(row)
    expected = {mapping[row[k+"_path"]][0]:row[k+"_sha256"] for k in ("pcb","schematic")}
    paths = {n:n for n in [row["pcb_path"],row["schematic_path"],row.get("project_path")] if n}
    candidate = _candidate(row["pcb_path"], paths)
    _assign_board_names([candidate])
    candidate["board_name"] = row["project"]
    project = build_project_record(dict(full_name=repo, default_branch=row["revision_sha"]), [candidate])
    base.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=base) as tmp:
        folder = Path(tmp)
        path = write_new_boards(repo.split("/")[0], project, folder/"config")
        key = identifier(read(path))
        if (ROOT/"config/part_details"/key).exists():
            raise ValueError("Already in live catalogue")
        dest = base/"config/part_details"/key
        with queue_lock(base/"locks"/key):
            if dest.exists():
                data = read(dest/"working.yaml")
                source = dest/"original"
                manifest = read(source/"source_manifest.yaml")
                verify(source, manifest)
                actual = {f["path"]:f["sha256"] for f in manifest["files"]}
                if (identifier(data) != key or manifest["upstream_commit"] != row["revision_sha"]
                        or manifest["upstream_design"] != candidate["project_file_path"]
                        or data["project_git_ref"] != row["revision_sha"]
                        or data["project_git_url"] != project["repository_url"]
                        or manifest["upstream_repository"] != project["repository_url"]
                        or data["project_file_path"] != candidate["project_file_path"]
                        or any(actual.get(k)!=v for k,v in expected.items())
                        or set(mapping.values()) != {(f["path"],f["source_url"]) for f in manifest["files"]}
                        or set(data["source"]["files"]) != {f["path"] for f in manifest["files"]}):
                    raise ValueError("Conflicting staged identity or links")
                status = "verified"
            else:
                source = path.parent/"original"
                files = []
                for raw, entry in payload(row,cache):
                    target = checked(source,entry["path"])
                    target.parent.mkdir(parents=True,exist_ok=True)
                    target.write_bytes(raw)
                    files.append(entry)
                if candidate["source_format"]=="kicad":
                    referenced_sheets(source/"working.kicad_sch")
                fmt = candidate["source_format"]
                warnings = ["Proposed intake only. Review hardware licensing and CAD before promotion."]
                manifest = dict(format=fmt, upstream_repository=project["repository_url"],
                                upstream_commit=row["revision_sha"], upstream_ref=row["revision_sha"],
                                upstream_design=candidate["project_file_path"], files=files, warnings=warnings)
                save(source/"source_manifest.yaml", manifest)
                verify(source, manifest)
                update_inputs(path, {"source": dict(format=fmt, folder="original",
                              files=[f["path"] for f in files], warnings=warnings)})
                dest.parent.mkdir(parents=True, exist_ok=True)
                path.parent.rename(dest)
                status = "staged"
            original = materialize(base/"parts"/key)
            verify(original, manifest)
            return status, key


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    row = json.loads(args.packet.read_bytes())
    key = hashlib.sha256((row["repository"].lower()+"/"+row["pcb_path"]).encode()).hexdigest()[:12]
    start = time.monotonic()
    STAGE.mkdir(parents=True,exist_ok=True)
    try:
        status,detail = stage(row,args.cache)
    except Exception as error:
        status,detail = "hold",str(error)
    event = dict(key=key,status=status,detail=detail,seconds=round(time.monotonic()-start,2),
                 utc=datetime.now(timezone.utc).isoformat())
    with queue_lock(STAGE/"locks"/"event_writer"):
        with (STAGE/"events.jsonl").open("a",encoding="utf8") as out:
            print(json.dumps(event),file=out)
    print(status,detail)
    if status=="hold":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
