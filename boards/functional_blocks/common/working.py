"""Paths relative to this checkout. Never import a board generator or publish to Git."""
from pathlib import Path
from hashlib import sha256
import json
import yaml

ROOT = Path(__file__).resolve().parents[3]
CONFIG = ROOT / 'config/functional_blocks'
LIB = ROOT / 'functional_block_parts'
REPORT = ROOT / 'report/functional_blocks'


def read(p):
    return yaml.load(p.read_bytes(), Loader=yaml.CSafeLoader)


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def save(p, value):
    if not isinstance(value, (str, bytes)):
        value = yaml.dump(value, Dumper=yaml.CSafeDumper, sort_keys=False, allow_unicode=True, width=115)
    data = value.encode() if isinstance(value, str) else value
    if not p.exists() or p.read_bytes() != data:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)


def catalog():
    cat = json.loads((ROOT / 'build/mcp/catalog.json').read_bytes())
    boards = cat['boards']
    if cat['errors'] or {p.name for p in (ROOT/'parts').glob('oomp_project_*')} != {b['id'] for b in boards}:
        raise ValueError("MCP inventory is incomplete. Check coverage before running the survey.")
    return boards
