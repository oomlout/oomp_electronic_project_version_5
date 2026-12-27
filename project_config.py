"""Local paths and public links for the independent project application."""
from pathlib import Path
import json
from component_library import locate, ensure
from functools import lru_cache

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / 'project_config.json').read_text(encoding='utf-8'))
PROJECT_PARTS = ROOT / 'parts'
COMPONENT_CHECKOUT = locate(ROOT, CONFIG)
COMPONENT_PARTS = COMPONENT_CHECKOUT / 'parts'
COMPONENT_INDEX = ROOT / 'build/component_catalog/matching_index.json'
PROJECT_URL = CONFIG['project_repository_url']
COMPONENT_URL = CONFIG['component_repository_url']
HOLDER_URL = CONFIG['holder_repository_url'].rstrip('/')
PAGES_URL = CONFIG['project_pages_url']
# Presentation filenames and their established GitHub Pages routes under each board.
BOARD_VIEWER_ROUTES = {
    'functional_blocks.html': 'functional_blocks.html',
    'board_explorer.html': 'board_explorer.html',
    'ibom.html': 'data/interactivehtmlbom/ibom.html',
}


@lru_cache(maxsize=1)
def _prepare_library():
    return ensure(ROOT, CONFIG, COMPONENT_CHECKOUT)


def ensure_components():
    parts = _prepare_library()
    if not parts.is_dir():
        raise FileNotFoundError(f"Component library disappeared during this run: {parts}. Restart after checkout finishes.")
    return parts


def component_parts(value=None):
    """Map default and historical saved paths to the checkout selected for this run."""
    path = (ROOT / value).resolve() if value else PROJECT_PARTS
    if path in (PROJECT_PARTS, ROOT/'component_catalog/parts', COMPONENT_PARTS):
        return ensure_components()
    return path


def component_artwork(parts, identifier, filename):
    directory = ensure_components() if parts == COMPONENT_PARTS else parts
    return directory / identifier / 'data' / filename
