"""Preserve old Eeschema inputs separately from Eagle and modern KiCad sheets."""
from hashlib import sha256
from pathlib import PurePosixPath
import re
from urllib.parse import quote
from urllib.request import urlopen

from boards.definitions.sources.working import checked


def inventory(stem, paths):
    """Retain a same-stem project and its candidate sheets from the inspected directory."""
    folder = PurePosixPath(stem).parent
    names = [name for name in paths if PurePosixPath(name).parent == folder]
    same = {stem.lower()+suffix for suffix in (".sch",".pro","-cache.lib","-rescue.lib")}
    sole_design = sum(name.lower().endswith((".kicad_pcb",".brd")) for name in names)==1
    selected = [name for name in names if name.lower() in same or
                (sole_design and name.lower().endswith(".sch"))]
    return sorted(selected) if any(n.lower()==stem.lower()+".sch" for n in selected) else []


def preserve(record, base, folder):
    paths = record.get("project_legacy_kicad_sources",[])
    if not paths:
        return [], []
    stem = record["project_file_path"]
    parent = PurePosixPath(stem).parent
    if (len(paths)>256 or record.get("project_source_format","kicad")!="kicad"
            or stem.lower()+".sch" not in {n.lower() for n in paths}):
        raise ValueError("Expected a legacy KiCad root schematic")
    entries, warnings = [], []
    for path in paths:
        source = PurePosixPath(path)
        if (source.parent!=parent or source.is_absolute() or ".." in source.parts or ":" in path
                or "\\" in path or not path.lower().endswith((".pro",".sch","-cache.lib","-rescue.lib"))):
            raise ValueError("Unexpected legacy KiCad companion path")
        url = base + quote(path)
        with urlopen(url,timeout=45) as response:
            raw = response.read(32_000_001)
        if not raw or len(raw)>32_000_000:
            raise ValueError(f"Review legacy file size: {path}")
        name = "legacy_kicad/"+source.name
        entry = dict(path=name,source_url=url,sha256=sha256(raw).hexdigest())
        if source.suffix.lower()==".sch":
            if not raw.lstrip(b"\xef\xbb\xbf \r\n").startswith(b"EESchema Schematic File Version"):
                raise ValueError(f"Expected an Eeschema schematic: {path}")
            entry["role"] = "root" if path.lower()==stem.lower()+".sch" else "supplemental"
            entry["symbol_records"] = len(re.findall(rb"(?m)^\$Comp\r?$",raw))
            entry["sheet_references"] = len(re.findall(rb"(?m)^\$Sheet\r?$",raw))
        destination = checked(folder,name)
        destination.parent.mkdir(parents=True,exist_ok=True)
        with destination.open("xb") as stream:
            stream.write(raw)
        entries.append(entry)
    warnings.append("Legacy Eeschema source preserved in legacy_kicad. Verify symbols and hierarchy before conversion.")
    return entries,warnings
