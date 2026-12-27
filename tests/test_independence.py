import importlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def test_imports_owned_by_project_checkout():
    for name in ['project_config','working_oomp_populate_project', 'action_generate',
                 'action_regenerate_all', 'action_regenerate_part', 'action_regenerate_board_explorer',
                 'action_unmatched_component_check', 'action_generate_usage',
                 'kicad_agents.kicad_processing_agent','kicad_agents.project_readme_action',
                 'kicad_agents.kicad_project_action','kicad_agents.production_jlc_agent']:
        module=importlib.import_module(name)
        assert Path(module.__file__).resolve().is_relative_to(ROOT)

def test_catalog_index_describes_the_selected_read_only_checkout():
    from action_sync_component_catalog import matching_index
    from project_config import COMPONENT_PARTS, COMPONENT_INDEX
    import hashlib
    index = matching_index()
    assert index['part_ids']
    assert not COMPONENT_INDEX.is_relative_to(COMPONENT_PARTS.parent)
    assert json.loads(COMPONENT_INDEX.read_bytes()) == index
    assert set(index['hashes']) == set(index['part_ids'])
    for identifier, expected in index['hashes'].items():
        data = (COMPONENT_PARTS/identifier/'working.yaml').read_bytes()
        assert hashlib.sha256(data).hexdigest() == expected


def test_saved_parts_argument_resolves_to_library():
    from project_config import component_parts, COMPONENT_PARTS
    assert component_parts(ROOT/'component_catalog/parts') == COMPONENT_PARTS
    assert component_parts('component_catalog/parts') == COMPONENT_PARTS
    assert component_parts()==COMPONENT_PARTS
    assert component_parts('parts')==COMPONENT_PARTS
    assert component_parts(ROOT/'parts')==COMPONENT_PARTS

def test_project_population_has_no_external_framework_import():
    import ast
    tree=ast.parse((ROOT/'action_generate.py').read_text())
    forbidden={'oomp','oomp_helper','oomp_populate_helper','oomlout_roboclick'}
    for node in ast.walk(tree):
        if isinstance(node,ast.Import):
            assert not any(alias.name in forbidden for alias in node.names)
        if isinstance(node,ast.ImportFrom): assert node.module not in forbidden
