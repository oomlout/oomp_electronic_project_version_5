"""Explicit recovery from the exact public GitHub design recorded for a missing board."""
import json
from pathlib import Path, PurePosixPath
from hashlib import sha256
from urllib.parse import urlsplit,quote,unquote
from urllib.request import urlopen
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory

from boards.definitions.working import read,save,update_inputs,identifier
from boards.definitions.sources.working import materialize, copy_file, checked


def linked_sheets(folder, root_url):
    """Use only in-tree sheet paths referenced by a saved GitHub schematic."""
    from kicad_agents.project_git_action import referenced_sheets
    if urlsplit(root_url).netloc != "raw.githubusercontent.com" or not root_url.startswith("https://"):
        raise ValueError("Expected the declared raw GitHub schematic URL")
    added = []
    folder = folder.resolve()

    def supply(target):
        name = target.relative_to(folder).as_posix()
        if target.suffix != ".kicad_sch" or len(added) >= 256:
            raise ValueError(f"Invalid or excessive schematic references: {name}")
        url = root_url.rsplit("/", 1)[0] + "/" + quote(name)
        with urlopen(url, timeout=45) as response:
            data = response.read()
        if b"(kicad_sch" not in data[:4096]:
            raise ValueError(f"Invalid schematic at {url}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        added.append(dict(path=name,source_url=url,sha256=sha256(data).hexdigest()))

    referenced_sheets(folder/"working.kicad_sch", supply=supply)
    return added


def complete_sheets(path):
    folder = path.parent/"original"
    manifest = folder/"source_manifest.yaml"
    data = read(manifest)
    url = next((e.get("source_url") for e in data["files"] if e["path"]=="working.kicad_sch"),None)
    if not url:
        if not (folder/"working.kicad_sch").is_file():
            return []
        record = read(path)
        repo = urlsplit(record["project_github_url"])
        if repo.netloc != "github.com" or len(repo.path.strip("/").split("/")) != 2:
            raise ValueError("Expected a GitHub project")
        url = ("https://raw.githubusercontent.com/" + quote(repo.path.strip("/")) + "/"
               + quote(record["project_git_ref"],safe="") + "/" + quote(record["project_file_path"]) + ".kicad_sch")
    with TemporaryDirectory() as tmp:
        for entry in data["files"]:
            name = entry["path"]
            if name.endswith(".kicad_sch"):
                copy_file(checked(folder,name),checked(Path(tmp),name))
        added = linked_sheets(Path(tmp),url)
        if added:
            for entry in added:
                target = checked(folder,entry["path"])
                if target.exists():
                    raise FileExistsError(target)
            for entry in added:
                copy_file(Path(tmp)/entry["path"],folder/entry["path"])
            data["files"].extend(added)
            fixed = {e["path"] for e in added}
            data["warnings"] = [w for w in data.get("warnings",[])
                                if w.split("unavailable local dependency ")[-1] not in fixed]
            save(manifest,data)
            update_inputs(path,{"source":dict(read(path)["source"],files=[e["path"] for e in data["files"]],
                                               warnings=data["warnings"])})
        return added


def fetch(path):
    record=read(path)
    folder=path.parent/"original"
    if (record.get("source") or {}).get("files") or any((folder/name).exists() for name in ("working.kicad_pcb","working.brd")):
        if (folder/"source_manifest.yaml").is_file():
            complete_sheets(path)
        return "existing"
    repo=urlsplit(record["project_github_url"])
    stem=record["project_file_path"]
    ref=record["project_git_ref"]
    if repo.netloc!="github.com" or len(repo.path.strip("/").split("/"))!=2 or ".." in PurePosixPath(stem).parts:
        raise ValueError("Expected a GitHub design and relative path")
    fmt=record.get("project_source_format","kicad")
    board_url=unquote(urlsplit(record.get("project_board_url","")).path)
    prefix=f"{repo.path}/blob/{ref}/"
    if board_url.startswith(prefix):
        upstream=board_url[len(prefix):].removesuffix(".brd").removesuffix(".kicad_pcb")
        if upstream.strip()==stem:
            stem=upstream
    extensions=[".brd",".sch"] if fmt=="eagle" else record["project_file_extensions"]
    required={".brd",".sch"} if fmt=="eagle" else {".kicad_pcb"}
    array=record.get("project_eagle_via_array")
    if array:
        if fmt!="eagle" or record["project_file_extensions"]!=[".brd"] or record.get("project_schematic_path"):
            raise ValueError("Reviewed via array requires a standalone Eagle PCB")
        extensions,required=[".brd"],{".brd"}
    if not required.issubset(extensions):
        raise ValueError("Incomplete source definition")
    base="https://raw.githubusercontent.com/"+quote(repo.path.strip("/"))+"/"+quote(ref,safe="")+"/"
    files=[]
    warnings=[]
    with TemporaryDirectory() as tmp:
        for ext in extensions:
            if ext not in (".brd",".sch",".kicad_pcb",".kicad_sch",".kicad_pro",".kicad_dru"):
                raise ValueError("Unsupported CAD extension")
            remote_name=record.get("project_source_paths",{}).get(ext,stem+ext)
            if remote_name.casefold()!=(stem+ext).casefold():
                raise ValueError("Source path spelling may only change case")
            if ext==".sch" and record.get("project_schematic_path"):
                from boards.ingestion.eagle.working import relative_schematic
                remote_name=relative_schematic(record["project_schematic_path"])
            url=base+quote(remote_name)
            try:
                with urlopen(url,timeout=45) as response:
                    data=response.read()
            except HTTPError as exc:
                if exc.code==404 and ext not in required:
                    warnings.append(f"Companion unavailable at {url}")
                    continue
                raise RuntimeError(f"{url} HTTP {exc.code}") from exc
            prefix={".brd":b"<eagle",".sch":b"<eagle",".kicad_sch":b"(kicad_sch",
                    ".kicad_pcb":b"(kicad_pcb",".kicad_pro":b"{",".kicad_dru":b"(version"}[ext]
            binary_eagle=fmt=="eagle" and data.startswith(b"\x10\x80")
            if binary_eagle:
                warnings.append(f"Legacy binary Eagle {ext} file. KiCad may require an XML re-export.")
            if not binary_eagle and prefix not in data[:4096]:
                raise ValueError(f"Not the requested file format: {url}")
            name="working"+ext
            (Path(tmp)/name).write_bytes(data)
            files.append(dict(path=name,source_url=url,sha256=sha256(data).hexdigest()))
        if array:
            from boards.ingestion.eagle.working import via_array
            if via_array((Path(tmp)/"working.brd").read_bytes())!=array:
                raise ValueError("Board differs from the reviewed Eagle via array")
            warnings.append("Board only. No Eagle schematic in the inspected revision.")
        if record.get("project_legacy_kicad_sources"):
            from boards.definitions.download.legacy.working import preserve
            legacy,notes=preserve(record,base,Path(tmp))
            files.extend(legacy)
            warnings.extend(notes)
        if fmt=="eagle" and record.get("project_schematic_path"):
            from boards.ingestion.eagle.working import check_pair
            check_pair((Path(tmp)/"working.brd").read_bytes(),(Path(tmp)/"working.sch").read_bytes())
        if (Path(tmp)/"working.kicad_sch").exists():
            root_url=next(e["source_url"] for e in files if e["path"]=="working.kicad_sch")
            files.extend(linked_sheets(Path(tmp),root_url))
        if any((folder/item["path"]).exists() for item in files):
            raise FileExistsError("Refusing to overwrite an existing source file")
        for item in files:
            copy_file(Path(tmp)/item["path"],folder/item["path"])
        save(folder/"source_manifest.yaml",dict(format=fmt,upstream_repository=record["project_git_url"],
            upstream_ref=ref,upstream_design=stem,files=files,warnings=warnings,
            **({"eagle_via_array":array} if array else {})))
        update_inputs(path,{"source":dict(format=fmt,folder="original",files=[f["path"] for f in files],warnings=warnings)})
    return fmt


def recover(path):
    try:
        result=fetch(path)
        board=path.parents[3]/"parts"/path.parent.name
        materialize(board)
        return dict(board=board.name,status=result)
    except Exception as e:
        return dict(board=path.parent.name,status="unavailable",error=str(e))


if __name__=="__main__":
    from project_config import ROOT
    paths=[p for p in sorted((ROOT/"config/part_details").glob("*/working.yaml"))
           if not read(p).get("source",{}).get("files")]
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows=[]
        for result in pool.map(recover,paths):
            print(result,flush=True)
            rows.append(result)
    report=ROOT/"build/board_assets/recovery.json"
    report.parent.mkdir(parents=True,exist_ok=True)
    report.write_text(json.dumps(rows,indent=2),encoding="utf-8")
