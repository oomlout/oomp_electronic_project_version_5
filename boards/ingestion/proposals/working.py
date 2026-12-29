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
    if (not name or path.is_absolute() or ".." in path.parts or str(path) != name or not path.parts
            or any(part.endswith((' ','.')) or part.lower()=='.git' or re.fullmatch(
                r'(?i)(con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\..*)?',part)
                   or any(ch in part for ch in '<>"|?*') for part in path.parts)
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
    legacy = bool(row.get('legacy_sheet')) and pcb.suffix=='.kicad_pcb'
    sheet = pcb.with_suffix(".sch" if eagle or legacy else ".kicad_sch")
    if pcb.suffix not in {".brd", ".kicad_pcb"} or str(sheet) != row["schematic_path"]:
        raise ValueError("Review legacy or differently named sheets separately")
    paths = {str(pcb): "working"+pcb.suffix, str(sheet): "working"+sheet.suffix}
    if row.get("project_path"):
        project = pcb.with_suffix(".pro" if legacy else ".kicad_pro")
        if eagle or str(project) != row["project_path"]:
            raise ValueError("Project does not match layout")
        paths[str(project)] = "working"+project.suffix
    if legacy:
        if not row.get('project_path') or row.get('extra_sheets') or row.get('dependencies'):
            raise ValueError('Expected one legacy project, cache and sheet')
        cache=pcb.with_name(pcb.stem+'-cache.lib')
        if not row.get('symbol_recovery'):
            paths[str(cache)]='working-cache.lib'
        modern=str(pcb.with_suffix('.kicad_pro'))
        if any(entry['path']==modern for entry in row.get('source_files',[])):
            paths[modern]='working.kicad_pro'
    for name in row.get("extra_sheets", []):
        sub = relative(name).relative_to(pcb.parent)
        if sub.suffix != ".kicad_sch" or eagle:
            raise ValueError("Invalid child sheet")
        paths[name] = str(sub)
    for name in row.get("dependencies", []):
        sub=relative(name).relative_to(pcb.parent)
        if eagle or (sub.name not in ("sym-lib-table","fp-lib-table") and sub.suffix not in (".kicad_sym",".kicad_mod",".kicad_dru")):
            raise ValueError("Unexpected dependency")
        if name in row.get('embedded',{}).get('tables',[]):
            if sub.name not in ('sym-lib-table','fp-lib-table') or len(sub.parts)!=1:
                raise ValueError('Only upstream tables may be archived')
            paths[name]='dependency_evidence/'+sub.name+'.txt'
        else:
            paths[name]=str(sub)
    for table, spec in row.get('local_libraries',{}).items():
        if table not in ('fp-lib-table','sym-lib-table') or table not in paths.values() or legacy or eagle:
            raise ValueError('Unexpected library table')
        for name,stored in spec['paths'].items():
            lib=relative(name)
            if name in paths or stored!='shared/'+name or not (lib.suffix=='.kicad_sym' or
                    lib.suffix=='.kicad_mod' and lib.parent.suffix=='.pretty'):
                raise ValueError('Invalid local library member')
            paths[name]=stored
    for i, name in enumerate(row.get("notices", [])):
        doc = relative(name)
        auxiliary = re.fullmatch(r"licen[cs]e/(?:Changes|Contrib|License_TAPR|License_CC_BY-SA)\.txt", name, re.I)
        auxiliary = auxiliary or re.fullmatch(r"licen[cs]e[_-]hardware(?:\.(?:txt|md))?", name, re.I)
        if not auxiliary and not re.fullmatch(r"(?:license|licence|copying|notice|(?:_rewrite_)?readme)(?:\.(?:md|txt|rst|markdown))?", doc.name, re.I):
            raise ValueError("Unexpected licence path")
        paths[name] = f"upstream/{i+1}-{doc.name}"
    if (len(paths) > 64 or len(set(n.lower() for n in paths.values())) != len(paths)
            or paths[str(sheet)] != "working"+sheet.suffix):
        raise ValueError("Review excessive or colliding paths")
    pins={}
    historical=row.get('historical_cache')
    if historical:
        if (not legacy or historical['path']!=str(cache)
                or not re.fullmatch('[0-9a-f]{40}',historical['commit']) or historical['commit']==revision):
            raise ValueError('Invalid historical dependency')
        members={item['path']:item['sha256'] for item in row['source_files']}
        related={n:members[n] for n,f in paths.items() if f.startswith('working.')}
        if (historical['unchanged']!=related or historical['sha256']!=members[str(cache)]
                or any(not re.fullmatch('[0-9a-f]{64}',h) for h in members.values())):
            raise ValueError('Historical cache requires byte-identical project files')
        pins[str(cache)]=historical['commit']
    return {name: (local, f"https://raw.githubusercontent.com/{repo}/{pins.get(name,revision)}/{quote(name)}")
            for name,local in paths.items()}


def size_limit(name):
    # Keep a bounded packet. Native boards with dense routing and zones may
    # account for most of the available 64 MB even without any model files.
    return 3*LIMIT if PurePosixPath(name).suffix in ('.kicad_pcb','.kicad_sch') else LIMIT


def auxiliary_placeholder(name):
    # Empty upstream notices or optional rule files can be genuine Git objects.
    p=PurePosixPath(name)
    return p.name.lower() in ('readme.md','readme.rst') or p.suffix=='.kicad_dru'


def payload(row, cache=None):
    hashes = {row[k+"_path"]:row[k+"_sha256"] for k in ("pcb","schematic")}
    for item in row.get("source_files", []):
        if item.get("sha256") and hashes.setdefault(item["path"], item["sha256"]) != item["sha256"]:
            raise ValueError("Conflicting packet hashes")
    total = 0
    for name, (local,url) in source_map(row).items():
        budget=min(size_limit(name),4*LIMIT-total)
        if cache:
            path = checked(cache, name)
            with path.open("rb") as stream:
                raw = stream.read(budget+1)
        else:
            with urlopen(url, timeout=35) as stream:
                raw = stream.read(budget+1)
        total += len(raw)
        empty_ok=auxiliary_placeholder(name) and hashes.get(name)==hashlib.sha256(b'').hexdigest()
        if (not raw and not empty_ok) or len(raw)>budget or total>4*LIMIT:
            raise ValueError("Review file size " + name)
        digest = hashlib.sha256(raw).hexdigest()
        if name in hashes and digest != hashes[name]:
            raise ValueError("Changed source " + name)
        ext = PurePosixPath(name).suffix
        header = {".brd": b"<eagle", ".sch": b"<eagle", ".kicad_sch": b"(kicad_sch",
                  ".kicad_pcb": b"(kicad_pcb", ".kicad_pro": b"{"}.get(ext)
        if row.get('legacy_sheet') and ext in ('.lib','.sch'):
            header=b'EESchema-LIBRARY Version ' if ext=='.lib' else b'EESchema Schematic File Version '
            if ext=='.sch' and raw.splitlines()[0] not in (header+b'2',header+b'4',header+b'5'):
                raise ValueError('Unsupported legacy source version')
        if header and header not in raw[:4096]:
            raise ValueError("Unexpected file type " + name)
        yield raw, dict(path=local, source_url=url, sha256=digest)


def stage(row, cache=None, base=STAGE, *, live=ROOT, definition_only=False):
    if row.get("hold"):
        raise ValueError(row["hold"])
    repo = row["repository"]
    mapping = source_map(row)
    expected = {mapping[row[k+"_path"]][0]:row[k+"_sha256"] for k in ("pcb","schematic")}
    paths = {n:n for n in [row["pcb_path"],row["schematic_path"],row.get("project_path")] if n}
    candidate = _candidate(row["pcb_path"], paths)
    _assign_board_names([candidate])
    candidate["board_name"] = row["project"]
    if row.get("adapter_code"):
        from boards.ingestion.collect.catalogue import adapter_key
        if row["adapter_code"]!=adapter_key(repo,relative(row["pcb_path"]).with_suffix("")):
            raise ValueError("Unverified adapter identity")
        candidate["board"]=row["adapter_code"]
    if row.get('distinct_folder'):
        selected=row['distinct_folder']
        pcb=relative(row['pcb_path'])
        if (not re.fullmatch('board(?:-latest)?|latest',pcb.stem)
                or not re.fullmatch(r'(?:board-)?(?:latest|r\d+)|board',pcb.parent.name)
                or selected!=pcb.parent.parent.name.replace('-','_')
                or not re.fullmatch('[a-z][a-z0-9_]+',selected)):
            raise ValueError('Require reviewed generic board inside a named source folder')
        candidate["board"]=selected
    project = build_project_record(dict(full_name=repo, default_branch=row["revision_sha"]), [candidate])
    base.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=base) as tmp:
        folder = Path(tmp)
        path = write_new_boards(repo.split("/")[0], project, folder/"config")
        key = identifier(read(path))
        if (live/"config/part_details"/key).exists():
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
                fmt = candidate["source_format"]
                warnings = ["Proposed intake only. Review hardware licensing and CAD before promotion."]
                manifest = dict(format=fmt, upstream_repository=project["repository_url"],
                                upstream_commit=row["revision_sha"], upstream_ref=row["revision_sha"],
                                upstream_design=candidate["project_file_path"], files=files, warnings=warnings)
                if row.get('embedded'):
                    from boards.ingestion.expansion.embedded import inspect
                    saved=row['embedded']
                    archived={n:(source/'dependency_evidence'/(relative(n).name+'.txt')).read_bytes()
                              for n in saved['tables']}
                    children=[(source/relative(n).relative_to(relative(row['pcb_path']).parent)).read_bytes()
                              for n in row['extra_sheets']]
                    if (not archived or row.get('local_libraries') or
                        inspect((source/'working.kicad_pcb').read_bytes(),
                                [(source/'working.kicad_sch').read_bytes(),*children],archived)!=saved):
                        raise ValueError('Embedded library verification differs')
                    manifest['embedded']=saved
                if row.get('local_libraries'):
                    manifest['local_libraries']=row['local_libraries']
                if row.get('historical_cache'):
                    manifest['historical_cache']=row['historical_cache']
                    warnings.append('The authored symbol cache comes from an earlier commit with identical PCB, schematic and project bytes. See its separate source URL.')
                if row.get('legacy_sheet'):
                    version=(source/'working.sch').read_bytes().splitlines()[0].split()[-1].decode('ascii')
                    if row.get('symbol_recovery'):
                        from boards.ingestion.legacy_recovery.production.library import install
                        install(source.parent,row)
                        manifest['symbol_recovery']=row['symbol_recovery']
                        warnings.append('Missing upstream cache. Symbols recovered from existing definitions and checked against PCB connectivity. Verify original edition and pin types before reuse. See recovery/evidence.json in the definition.')
                        version=(source/'working.sch').read_bytes().splitlines()[0].split()[4].decode('ascii')
                    if version not in ('2','4','5'):raise ValueError('Unsupported legacy source version')
                    manifest['legacy_sheet']='Eeschema '+version
                    warnings.append('Review translated schematic and project settings against working.sch and working.pro.')
                save(source/"source_manifest.yaml", manifest)
                verify(source, manifest)
                # Native project roots still carry the original primary filename.
                # The verified manifest proves which file became working.kicad_sch.
                if fmt=="kicad" and not row.get('legacy_sheet'):
                    referenced_sheets(source/"working.kicad_sch")
                update_inputs(path, {"source": dict(format=fmt, folder="original",
                              files=[f["path"] for f in files], warnings=warnings)})
                dest.parent.mkdir(parents=True, exist_ok=True)
                path.parent.rename(dest)
                status = "staged"
            if definition_only:
                return status, key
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
