from unittest.mock import Mock

import action_run_normalized_eagle as runner


def test_match_resume_clear_and_rebuild(tmp_path, monkeypatch):
    board = tmp_path/'parts/oomp_project_example'
    normalized = board/'oomp_normalized'
    converted = normalized/'original_converted'
    converted.mkdir(parents=True)
    (board/'working.yaml').write_text('name: example\n')
    pcb = converted/'working.kicad_pcb'
    pcb.write_text('(kicad_pcb (version 20240108) (generator pcbnew))')
    schematic = converted/'working.kicad_sch'
    schematic.write_text('(kicad_sch (version 20240108))')
    checkpoint = Mock()
    checkpoint.record.side_effect = lambda board, on_saved: on_saved()
    runner.run_action(board, 'match', checkpoint)
    assert runner.run_action(board, 'match', checkpoint) == 'current'
    assert checkpoint.record.call_count == 1
    runs = board/'data_not_in_git'
    assert len(list(runs.glob('run-*'))) == 1
    # The saved workbook predates the skip check and already has fingerprints.
    (board/'working.yaml').write_text('name: example\nproject_match_blocked: {U1: review}\n')
    assert not runner.match_is_current(board, runner.FileHashes())
    (board/'working.yaml').write_text('name: example\n')
    schematic.write_text('(kicad_sch (version 20240108) (uuid changed))')
    assert not runner.match_is_current(board, runner.FileHashes())
    schematic.write_text('(kicad_sch (version 20240108))')
    old_index = runner.COMPONENT_PARTS.parent/'matching_index.json'
    files = runner.FileHashes()
    get = files.get
    monkeypatch.setattr(files, 'get', lambda path: 'changed' if path == old_index else get(path))
    assert not runner.match_is_current(board, files)

    report = normalized/'presentation/part_counts.json'
    report.unlink()
    runner.run_action(board, 'match')
    assert report.is_file()
    image = normalized/'presentation/image.png'
    image.write_bytes(b'keep')
    runner.run_action(board, 'clear-match')
    assert all(not (normalized/name).exists() for name in runner.MATCH_OUTPUTS)
    assert runner.run_action(board, 'clear-match') == 'current'
    assert pcb.exists() and image.read_bytes() == b'keep'
    runner.run_action(board, 'match')
    assert all((normalized/name).is_file() for name in runner.MATCH_OUTPUTS)
    assert runner.run_action(board, 'match') == 'current'
    assert len(list(runs.glob('run-*'))) == 3

    original = normalized/'original'
    original.mkdir()
    (original/'source_manifest.yaml').write_text('{}')
    with monkeypatch.context() as local:
        local.setattr(runner, 'ROOT', tmp_path)
        assert runner.match_queue('match', None) == 0
    log, = (board/'log').glob('run-*.log')
    assert 'Skipped matching' in log.read_text(encoding='utf-8')
    assert len(list(runs.glob('run-*'))) == 3
