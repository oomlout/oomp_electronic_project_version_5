"""Local inputs and deterministic, atomic publication."""
import hashlib
import json
import os
import time
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "report/board_atlas"
NAV = ROOT / "navigation/atlas"
CONFIG = ROOT / "config/board_atlas"
DEFS = ROOT / "config/part_details"
INDEX = ROOT / "build/mcp/catalog.json"
STATUS = "analysis/documentation_status.yaml"
ATLAS = "presentation/atlas"
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def base(key):
    return ROOT / "parts" / key / "oomp_normalized"


def relative(path):
    return path.relative_to(ROOT).as_posix()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return yaml.load(path.read_bytes(), Loader=LOADER) or {}


def encode(record):
    return json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def publish(path, data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    if path.is_file() and path.read_bytes() == data:
        return False
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
    tmp.write_bytes(data)
    for attempt in range(7):
        try:
            tmp.replace(path)
            break
        except PermissionError:
            if attempt == 6:
                raise
            time.sleep(.05 * 2**attempt)
    return True


def definitions(key):
    folder = DEFS / key
    manifest = folder / "original/source_manifest.yaml"
    info = load(folder / "working.yaml")
    sources = load(manifest)
    return info, manifest, sources


def check_sources(manifest, sources):
    files = sources.get("files", [])
    return bool(files) and all(
        (manifest.parent / entry["path"]).is_file()
        and digest((manifest.parent / entry["path"]).read_bytes()) == entry["sha256"]
        for entry in files
    )
