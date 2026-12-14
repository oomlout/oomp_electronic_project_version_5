"""Local paths and public links for the independent project application."""
from pathlib import Path
import json
import hashlib
import os
from functools import lru_cache

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / 'project_config.json').read_text(encoding='utf-8'))
PROJECT_PARTS = ROOT / 'parts'
COMPONENT_PARTS = ROOT / 'component_catalog' / 'parts'
PROJECT_URL = CONFIG['project_repository_url']
COMPONENT_URL = CONFIG['component_repository_url']
HOLDER_URL = CONFIG['holder_repository_url'].rstrip('/')
PAGES_URL = CONFIG['project_pages_url']
# Presentation filenames and their established GitHub Pages routes under each board.
BOARD_VIEWER_ROUTES = {
    'board_explorer.html': 'board_explorer.html',
    'ibom.html': 'data/interactivehtmlbom/ibom.html',
}

def component_parts(value=None):
    # Older saved action records use "parts". They now refer to the local
    # dependency snapshot, never to the project-only output directory.
    if value is None or str(value).replace('\\', '/') in ('parts', str(ROOT / 'parts').replace('\\', '/')):
        return COMPONENT_PARTS
    path = Path(value)
    return path.resolve() if path.is_absolute() else (ROOT / path).resolve()

@lru_cache(maxsize=2)
def _artwork_index(path, mtime):
    return json.loads(path.read_text(encoding='utf-8'))


@lru_cache(maxsize=4096)
def _verified_file(path, mtime, size, expected):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest() == expected


def component_artwork(parts, identifier, filename):
    """Use saved snapshot artwork or a checksum-verified file from a text-only sync."""
    relative = Path(identifier)/'data'/filename
    local = parts/relative
    index = parts.parent/'artwork_index.json'
    if local.is_file() or not index.is_file():
        return local
    digest = _artwork_index(index, index.stat().st_mtime_ns).get(relative.as_posix())
    if digest:
        source = Path(os.environ.get('OOMP_ARTWORK_PARTS') or ROOT/CONFIG['component_sync_source']/'parts').resolve()
        candidate = (source/relative).resolve()
        if candidate.is_relative_to(source) and candidate.is_file():
            stat = candidate.stat()
            if _verified_file(candidate, stat.st_mtime_ns, stat.st_size, digest):
                return candidate
    return local
