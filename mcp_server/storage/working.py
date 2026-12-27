"""Only exact board IDs and server-defined asset names reach the filesystem."""
from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
import os
import re
import tempfile
import threading

from kicad_agents.work_queue import queue_lock

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "mcp_server"
LOCK = threading.RLock()


def checked(root, *parts):
    path = root.joinpath(*parts)
    if path.resolve() != path.absolute() or not path.is_relative_to(root):
        raise ValueError("Expected an unlinked local project path")
    return path


def board_dir(identifier):
    if not re.fullmatch(r"oomp_project_github_[a-z0-9_]+", identifier):
        raise ValueError("Use a complete board ID from search_boards")
    if not checked(ROOT, "config", "part_details", identifier, "working.yaml").is_file():
        raise ValueError("Unknown board ID")
    return checked(ROOT, "parts", identifier, "oomp_normalized")


def design(base):
    for folder in ("original_converted", "original", "oomp"):
        pcb = checked(base, folder, "working.kicad_pcb")
        if pcb.is_file():
            return pcb
    raise ValueError("No KiCad PCB available. Run the board conversion first.")


def assets(base):
    return checked(base, "mcp_assets")


@contextmanager
def writing(base):
    with LOCK, queue_lock(checked(base.parent, "data_not_in_git"), wait=True):
        yield


def digest(data):
    return sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)+"\n").encode()


def read_json(path, default=None):
    return json.loads(path.read_bytes()) if path.is_file() else default


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        f.write(data)
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def publish(folder, name, data, previous):
    path = checked(folder, name)
    new_hash = digest(data)
    if path.exists():
        old_hash = digest(path.read_bytes())
        if old_hash == new_hash:
            return new_hash
        if old_hash != previous.get(name):
            raise ValueError(f"Locally edited asset {name}. Move it aside before rebuilding.")
    save(path, data)
    return new_hash


def page(rows, offset, limit, maximum=100):
    if offset < 0 or not 1 <= limit <= maximum:
        raise ValueError(f"Use a nonnegative offset and a limit between 1 and {maximum}")
    return {"total":len(rows), "offset":offset, "items":rows[offset:offset+limit],
            "next_offset":offset+limit if offset+limit < len(rows) else None}
