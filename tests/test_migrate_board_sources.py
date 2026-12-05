from pathlib import Path
import hashlib

import pytest
import yaml

from action_migrate_board_sources import migrate


def write(folder, name, data):
    path = folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def test_source_only_copy(tmp_path):
    src, dst = tmp_path/'old', tmp_path/'new'
    for board in ('eagle', 'native', 'missing'):
        write(src/board, 'working.yaml', b'project_git_ref: main\r\n')
    write(src/'eagle', 'data/source_eagle.brd', b'board\r\n')
    write(src/'eagle', 'data/original/source_eagle.sch', b'schematic')
    write(src/'eagle', 'data/kicad_file.kicad_pcb', b'converted')
    write(src/'eagle', 'data/generated_data/project.json', b'generated')
    write(src/'native', 'data/kicad_file.kicad_pcb', b'pcb')
    write(src/'native', 'data/kicad_file.kicad_sch', b'(property "Sheetfile" "sheets/power.kicad_sch")')
    write(src/'native', 'data/kicad_file_sheets/sheets/power.kicad_sch', b'child')
    write(src/'native', 'data/fp-lib-table', b'(uri "${KIPRJMOD}/lib.pretty")')
    write(src/'native', 'data/lib.pretty/one.kicad_mod', b'footprint')
    write(src/'native', 'data/error.txt', b'source problem')
    result = migrate(src, dst)
    assert result['formats'] == {'eagle': 1, 'missing': 1, 'kicad': 1}
    assert len(result['warnings']['native']) == 1 and 'missing' in result['warnings']
    for board in ('eagle', 'native', 'missing'):
        original = dst/board/'oomp_normalized/original'
        records = yaml.safe_load((original/'source_manifest.yaml').read_bytes())['files']
        for record in records:
            assert (original/record['path']).read_bytes() == (src/board/record['archive_path']).read_bytes()
            assert hashlib.sha256((original/record['path']).read_bytes()).hexdigest() == record['sha256']
        assert (dst/board/'working.yaml').read_bytes() == (src/board/'working.yaml').read_bytes()
    assert {p.name for p in (dst/'eagle/oomp_normalized/original').iterdir()} == {
        'working.brd', 'working.sch', 'source_manifest.yaml'}
    with pytest.raises(ValueError):
        migrate(src, dst)


def test_refuses_overlap_and_never_publishes_partial_tree(tmp_path):
    src, dst = tmp_path/'archive', tmp_path/'new'
    write(src, 'board/working.yaml', b'{}')
    write(src, 'board/data/kicad_file.kicad_sch', b'root')
    write(src, 'board/data/kicad_file_sheets/working.kicad_sch', b'collision')
    with pytest.raises(ValueError):
        migrate(src, src/'nested')
    with pytest.raises(FileExistsError):
        migrate(src, dst)
    assert not dst.exists()
    assert (src/'board/data/kicad_file_sheets/working.kicad_sch').read_bytes() == b'collision'
