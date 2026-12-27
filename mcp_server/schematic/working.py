"""Schematic caches are independent of PCB routing. Never write in the CAD directories."""
import json
import re
from pathlib import Path

import pymupdf

from boards.cad.schematic import working as parser
from mcp_server.schematic.export import working as cli
from mcp_server.storage.working import (assets, checked, digest, encode, publish, read_json, save, writing, LOCK)

RECIPE = digest(Path(parser.__file__).read_bytes()+Path(cli.__file__).read_bytes())
UNAVAILABLE = "No normalized KiCad schematic. PCB connectivity cannot substitute for a schematic."


def folder(base):
    return checked(assets(base), "schematic")


def cache_key(name, files):
    return dict(source=name, source_sha256=cli.fingerprint(name,files), recipe=RECIPE)


def read_file(dest, manifest, filename):
    data = checked(dest,filename).read_bytes()
    if digest(data) != manifest["files"][filename]:
        raise ValueError(f"Edited or corrupt schematic/{filename}. Review before rebuilding.")
    return data


def cached(base, key, pdf=False):
    dest = folder(base)
    manifest = read_json(checked(dest,"manifest.json"),{})
    if any(manifest.get(k)!=v for k,v in key.items()):
        return None
    if not all(checked(dest,n).is_file() for n in ("netlist.json","sheets.pdf")):
        return None
    report = json.loads(read_file(dest,manifest,"netlist.json"))
    return report, read_file(dest,manifest,"sheets.pdf") if pdf else None


def store(base, name, files, xml, pdf):
    key = cache_key(name, files)
    result = parser.parse(xml, files)
    result["scope"] = "project"
    if isolated_path(files):
        result["scope"] = "isolated_sheet"
        result["warnings"].append("Only a child sheet was supplied. KiCad exported it as a temporary standalone sheet. Parent connections are unknown.")
    elif portable(files) is not files:
        result["warnings"].append("Temporary project used local sheets in place of obsolete paths. Sheet or project UUIDs matched.")
    with LOCK, pymupdf.open(stream=pdf,filetype="pdf") as doc:
        if len(doc) != len(result["sheets"]):
            raise ValueError(f"KiCad exported {len(doc)} pages for {len(result['sheets'])} sheets")
        for sheet, page in zip(result["sheets"],doc):
            sheet["size_mm"] = [round(x*25.4/72,3) for x in (page.rect.width,page.rect.height)]
    result.update(key, board_id=base.parent.name)
    dest = folder(base)
    path = checked(dest,"manifest.json")
    with writing(base):
        if cli.fingerprint(*cli.inputs(base)) != key["source_sha256"]:
            raise ValueError("Schematic changed during export. Retry.")
        previous = read_json(path,{}).get("files",{})
        current = {}
        for filename,data in [("netlist.json",encode(result)),("sheets.pdf",pdf)]:
            current[filename] = publish(dest,filename,data,previous)
        save(path,encode(dict(**key,files=current,counts=result["counts"],exporter=result["exporter"])))
    return result


def isolated_path(files):
    if set(files)!={cli.ROOT_SHEET}:
        return None
    data = files[cli.ROOT_SHEET]
    if b"(sheet_instances" in data or re.search(rb"\(sheet\s",data):
        return None
    paths = set(re.findall(rb'\(path\s+"([^"]+)"',data))
    if len(paths)==1:
        path = next(iter(paths))
        if re.fullmatch(rb"(?:/[0-9a-fA-F-]{36}){2,}",path):
            return path
    return None


def portable(files):
    """Rebind a stale root path only to a saved sheet with the same instance UUID."""
    if path := isolated_path(files):
        data = files[cli.ROOT_SHEET]
        uid = re.search(rb'\(uuid\s+"?([0-9a-fA-F-]{36})',data)
        if not uid:
            raise ValueError("Cannot locate a standalone sheet UUID")
        data = re.sub(rb'\(path\s+"'+re.escape(path)+rb'"',b'(path "/'+uid[1]+b'"',data)
        return {cli.ROOT_SHEET:data.rstrip()[:-1]+b'(sheet_instances (path "/" (page "1")))\n)'}
    if "working.kicad_pro" not in files:
        return files
    project = json.loads(files["working.kicad_pro"])
    changed = False
    roots = project.get("schematic",{}).get("top_level_sheets",[]) or []
    for sheet in roots:
        name = sheet["filename"].replace("\\","/")
        leaf = name.rsplit("/",1)[-1]
        uid = sheet.get("uuid","")
        target = leaf if leaf in files else cli.ROOT_SHEET
        if (uid=="00000000-0000-0000-0000-000000000000" and len(roots)==1 and
                len(project.get("sheets",[]))==1 and len(files)==2 and
                project.get("meta",{}).get("filename")==leaf.removesuffix(".kicad_sch")+".kicad_pro"):
            uid = project["sheets"][0][0]
        if (name not in files and leaf.endswith(".kicad_sch")
                and uid and uid.encode() in files.get(target,b"")):
            sheet["filename"] = target
            changed = True
    return {**files,"working.kicad_pro":encode(project)} if changed else files


def load(base, *, pdf=False, force=False):
    from mcp_server.schematic.supplement.working import supplement
    name, files = cli.inputs(base)
    if not files:
        raise ValueError(UNAVAILABLE)
    if not force:
        saved = cached(base,cache_key(name,files),pdf)
        if saved is not None:
            return supplement(base,saved[0]),saved[1]
    xml, data = cli.export(portable(files))
    report = store(base,name,files,xml,data)
    return supplement(base,report), data if pdf else None
