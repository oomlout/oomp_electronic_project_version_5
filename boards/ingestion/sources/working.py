"""Acquire immutable source packages for completed repository import packets."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import time
from urllib.parse import quote
from urllib.request import urlopen

from boards.definitions.download.working import fetch
from boards.definitions.sources.working import checked, checksum
from boards.definitions.working import identifier, read, save, update_inputs
from kicad_agents.work_queue import queue_lock
from project_config import ROOT

STATE = ROOT/"data_not_in_git/ingestion_swarm"
CONFIG = ROOT/"config/part_details"
DOCUMENT = re.compile(r"(?:readme|licen[sc]e|copying|notice)(?:\.(?:md|txt|rst|markdown))?",re.I)


def documents(packet, result):
    inspection = read(packet.with_name("inspection.yaml"))
    if inspection.get("commit") != result["commit"] or inspection.get("repository") != result["repository"]:
        raise ValueError("Inspection and result disagree")
    if "source_documents" in inspection:
        return inspection["source_documents"]
    # Older packets did not retain the top-level names.
    url = f"https://api.github.com/repos/{result['repository']}/git/trees/{result['commit']}"
    with urlopen(url,timeout=25) as response:
        tree = json.load(response)
    return [item["path"] for item in tree["tree"] if item["type"]=="blob"]


def find_definition(result,item):
    name = Path(result["definition_file"]).parent.name
    if not re.fullmatch("oomp_project_github_[a-z0-9_]+",name):
        raise ValueError("Invalid imported ID")
    path = CONFIG/name/"working.yaml"
    first = read(path)
    first_slug = first.get("project_board","")
    if first_slug and first_slug!=item["board"]:
        suffix = "_"+first_slug+"_current"
        if not name.endswith(suffix) or not re.fullmatch("[a-z0-9_]+",item["board"]):
            raise ValueError("Cannot resolve sibling ID")
        path = CONFIG/(name[:-len(suffix)]+"_"+item["board"]+"_current")/"working.yaml"
    data = read(path)
    repository = result["repository"]
    if not re.fullmatch(r"[\w.-]+/[\w.-]+",repository) or ".." in repository.split("/"):
        raise ValueError("Invalid repository name")
    if not re.fullmatch("[0-9a-f]{40}", result["commit"]):
        raise ValueError("Missing inspected Git revision")
    if (identifier(data)!=path.parent.name or data.get("project_version")!="current"
            or data["project_github_url"].rstrip("/").casefold()!="https://github.com/"+repository.casefold()
            or data.get("project_source_format","kicad")!=item["format"]
            or data["project_file_path"]!=str(Path(item["path"]).with_suffix("").as_posix())):
        raise ValueError("Definition no longer matches import packet")
    return path


def verify(folder, manifest):
    if not manifest.get("files"):
        raise ValueError("Empty manifest")
    for e in manifest["files"]:
        if checksum(checked(folder,e["path"]))!=e["sha256"]:
            raise ValueError("Source hash mismatch: "+e["path"])


def associate_product(path, packet, result, owned):
    from boards.ingestion.products.working import product_fields
    folder = path.parent/"original"
    manifest = read(folder/"source_manifest.yaml")
    if manifest.get("upstream_commit") != result["commit"]:
        return None
    before = path.read_bytes()
    data = read(path)
    fields, evidence = product_fields(data, folder, manifest, packet)
    if fields:
        if not owned or (ROOT/"parts"/path.parent.name).exists():
            return dict(evidence, action="review existing publication")
        if before != path.read_bytes():
            raise ValueError("Definition changed during product check")
        update_inputs(path, fields)
        if read(path) != dict(data, **fields):
            raise ValueError("Product update verification failed")
        return dict(evidence, action="attached")
    return evidence


def acquire(path,packet,result):
    before = path.read_bytes()
    data = read(path)
    folder = path.parent/"original"
    manifest = folder/"source_manifest.yaml"
    if manifest.exists():
        original = read(manifest)
        verify(folder,original)
        if set(data.get("source",{}).get("files",[])) != {e["path"] for e in original["files"]}:
            raise ValueError("Source manifest and definition links disagree. Review before continuing.")
        return "existing",len(original["files"]),original.get("warnings",[])
    if folder.exists() or data.get("source",{}).get("files"):
        raise ValueError("Incomplete original folder or pre-existing source declaration")
    revision = result["commit"]
    # Keep the configured moving ref. Pin downloads and provenance to the inspected revision.
    with TemporaryDirectory(dir=STATE) as temp:
        staged = Path(temp)/"working.yaml"
        save(staged,dict(data,project_git_ref=revision))
        fetch(staged)
        original = staged.parent/"original"
        info = read(original/"source_manifest.yaml")
        info.update(upstream_commit=revision,upstream_ref=data["project_git_ref"])
        try:
            names = documents(packet,result)
        except (OSError,ValueError,KeyError) as exc:
            names = []
            info["warnings"].append(f"Review upstream README and licence inventory: {exc}")
        for name in names:
            if not DOCUMENT.fullmatch(name):
                continue
            url = f"https://raw.githubusercontent.com/{result['repository']}/{revision}/{quote(name)}"
            dest = original/("README.upstream.md" if name.lower()=="readme.md" else name)
            try:
                with urlopen(url,timeout=35) as response:
                    raw = response.read(2_000_001)
                if len(raw)>2_000_000 or not raw:
                    raise ValueError("Unexpected document size")
                with dest.open("xb") as stream:
                    stream.write(raw)
                info["files"].append(dict(path=dest.name,source_url=url,sha256=checksum(dest)))
            except (OSError,ValueError) as exc:
                info["warnings"].append(f"Review {url}: {exc}")
        save(original/"source_manifest.yaml",info)
        verify(original,info)
        source = dict(format=info["format"],folder="original",files=[e["path"] for e in info["files"]],
                      warnings=info["warnings"])
        if path.read_bytes()!=before or folder.exists():
            raise ValueError("Definition or sources changed during download")
        # Publish the complete directory at once. Keep the source even on a later YAML conflict.
        original.rename(folder)
        if path.read_bytes()!=before:
            raise ValueError("Concurrent definition change. Review source links.")
        update_inputs(path,{"source":source})
        if read(path)!=dict(data,source=source):
            raise ValueError("Definition verification failed")
        verify(folder,read(manifest))
        return "acquired",len(info["files"]),info["warnings"]


def adopt(path, packet, result):
    """Validate a manually acquired, unpublished board against a fresh pinned copy."""
    before = path.read_bytes()
    record = read(path)
    original = path.parent/"original"
    manifest = original/"source_manifest.yaml"
    saved = manifest.read_bytes()
    info = read(manifest)
    verify(original,info)
    if ((ROOT/"parts"/path.parent.name).exists() or info.get("upstream_commit",result["commit"])!=result["commit"]
            or info.get("upstream_design")!=record["project_file_path"]
            or info.get("format")!=record.get("project_source_format","kicad")
            or set(record["source"]["files"])!={e["path"] for e in info["files"]}):
        raise ValueError("Review publication, source identity or file list before adopting")
    with TemporaryDirectory(dir=STATE) as scratch:
        fresh = Path(scratch)/"working.yaml"
        save(fresh,{k:v for k,v in record.items() if k!="source"})
        acquire(fresh,packet,result)
        staged = fresh.parent/"original"
        remote = read(staged/"source_manifest.yaml")
        old = {e["path"]:e["sha256"] for e in info["files"]}
        new = {e["path"]:e["sha256"] for e in remote["files"]}
        extra = set(new)-set(old)
        if not old.items()<=new.items() or any(name.startswith("working.") for name in extra):
            raise ValueError("Preserved source files differ from inspected revision")
        if path.read_bytes()!=before or manifest.read_bytes()!=saved:
            raise ValueError("Definition or manifest changed during adoption")
        verify(original,info)
        for name in extra:
            with checked(original,name).open("xb") as target:
                target.write(checked(staged,name).read_bytes())
        info["upstream_commit"] = result["commit"]
        info["files"].extend(e for e in remote["files"] if e["path"] in extra)
        verify(original,info)
        save(manifest,info)
        if extra:
            update_inputs(path,dict(source=dict(record["source"],files=[e["path"] for e in info["files"]])))
        return "acquired",len(info["files"]),info.get("warnings",[])+remote.get("warnings",[])


def packets():
    for sub in ("import_runs","serialized_imports"):
        yield from sorted((STATE/sub).rglob("result.yaml"))


def log(**event):
    line = json.dumps(dict(time=datetime.now(timezone.utc).isoformat(),**event),ensure_ascii=False)
    with (STATE/"source_intake.jsonl").open("a",encoding="utf8") as f:
        print(line,file=f)
    print(line,flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--follow",action="store_true",help="Continue watching completed import packets")
    parser.add_argument("--exclude",action="append",default=[],help="Board IDs owned by other workers")
    parser.add_argument("--only",help="Acquire just this board")
    parser.add_argument("--adopt",action="append",default=[],help="Verify and enqueue this manually sourced, unpublished board")
    args = parser.parse_args()
    seen = set()
    failures = 0
    with queue_lock(STATE/"source_worker"):
        from boards.ingestion.status.working import events
        owned = {(r["id"],r["commit"]) for r in events(STATE/"source_intake.jsonl")
                 if r["status"] == "acquired"}
        while True:
            for packet in packets():
                if packet in seen:
                    continue
                result = read(packet)
                for item in result["boards_added"]:
                    board_id = None
                    try:
                        path = find_definition(result,item)
                        board_id = path.parent.name
                        if board_id in args.exclude or (args.only and board_id!=args.only):
                            continue
                        manual = board_id in args.adopt and (board_id,result["commit"]) not in owned
                        status,count,notes = (adopt if manual else acquire)(path,packet,result)
                        try:
                            product = associate_product(path,packet,result,
                                status=="acquired" or (board_id,result["commit"]) in owned)
                        except Exception as exc:
                            product = {"reason":"product review required","error":str(exc)}
                        log(id=board_id,status=status,files=count,warnings=notes,commit=result["commit"],
                            product=product,adopted=manual)
                    except Exception as exc:
                        failures += 1
                        log(id=board_id,packet=str(packet.relative_to(STATE)),design=item["path"],
                            status="error",error=str(exc))
                seen.add(packet)
            if not args.follow or (STATE/"stop_sources").exists():
                break
            time.sleep(15)
    return int(bool(failures))


if __name__=="__main__":
    raise SystemExit(main())
