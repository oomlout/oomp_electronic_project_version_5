"""A snapshot keeps its text and verifies artwork in the electronics checkout."""
import json

import action_sync_component_catalog as catalog
from project_config import component_artwork


def test_text_only_snapshot_and_verified_artwork(tmp_path, monkeypatch):
    work = tmp_path/'project'
    work.mkdir()
    electronics = tmp_path/'electronics'
    identifier = 'electronic_test'
    part = electronics/'parts'/identifier
    library = part/'data/kicad'
    library.mkdir(parents=True)
    (part/'working.yaml').write_text('taxonomy_2: test')
    (library/'test.kicad_mod').write_text('(footprint "test")')
    (library/'metadata.json').write_text('{}')
    (library/'photo.png').write_bytes(b'photo')
    (library/'body.step').write_bytes(b'model')
    artwork = part/'data/working_svg_assembly.svg'
    artwork.write_text('<svg/>')
    monkeypatch.setattr(catalog, 'ROOT', work)
    monkeypatch.setattr(catalog.subprocess, 'check_output', lambda *args, **kwargs: 'abc123')
    monkeypatch.setenv('OOMP_ARTWORK_PARTS', str(electronics/'parts'))

    catalog.sync(electronics)
    snapshot = work/'component_catalog/parts'
    copied = {p.relative_to(snapshot/identifier).as_posix()
              for p in (snapshot/identifier).rglob('*') if p.is_file()}
    assert copied == {'working.yaml', 'data/kicad/test.kicad_mod', 'data/kicad/metadata.json'}
    index = json.loads((snapshot.parent/'artwork_index.json').read_text())
    assert index[f'{identifier}/data/{artwork.name}'] == catalog.digest(artwork)
    assert component_artwork(snapshot, identifier, artwork.name) == artwork
    artwork.write_text('<svg>changed</svg>')
    assert not component_artwork(snapshot, identifier, artwork.name).is_file()
