from unittest.mock import Mock

import pytest
import yaml

import action_run_normalized_eagle as runner


def manifest(original, fmt):
    rows = [{'path': path.name, 'sha256': runner.checksum(path)}
            for path in original.glob('working.*')]
    (original/'source_manifest.yaml').write_text(yaml.safe_dump({'format': fmt, 'files': rows}))
    return rows


def test_windows_long_eagle_paths_use_a_short_import_folder(tmp_path, monkeypatch):
    board = tmp_path / ('sensor_' * 23)
    original = board / 'oomp_normalized/original'
    original.mkdir(parents=True)
    for name in ('working.brd', 'working.sch'):
        (original / name).write_text(name)
    manifest(original, 'eagle')
    monkeypatch.setattr(runner.sys, 'platform', 'win32')
    monkeypatch.setattr(runner, 'find_kicad_cli', lambda: 'kicad-cli')
    monkeypatch.setattr(runner, 'supports_project_import', lambda cli: True)

    def fake_import(cli, source, destination):
        assert board not in destination.parents
        assert (source / 'working.brd').read_text() == 'working.brd'
        assert (source / 'working.sch').read_text() == 'working.sch'
        for ext in ('kicad_pcb', 'kicad_sch', 'kicad_pro'):
            (destination / f'working.{ext}').write_text('converted')
        (destination / 'symbols.pretty').mkdir()
        (destination / 'symbols.pretty/sensor.kicad_mod').write_text('footprint')

    monkeypatch.setattr(runner, 'import_eagle', fake_import)
    runner.run_action(board, 'convert')
    assert (original.parent / 'original_converted/symbols.pretty/sensor.kicad_mod').read_text() == 'footprint'
    assert runner.run_action(board, 'convert') == 'current'


def test_native_resume_source_change_missing_and_edited_outputs(tmp_path):
    original = tmp_path/'oomp_normalized/original'
    original.mkdir(parents=True)
    pcb = original/'working.kicad_pcb'
    pcb.write_text('first')
    manifest(original, 'kicad')
    checkpoint = Mock()
    checkpoint.record.side_effect = lambda board, on_saved: on_saved()
    def convert():
        runner.run_action(tmp_path, 'convert', checkpoint)
    convert()
    convert()
    assert checkpoint.record.call_count == 1
    assert len(list((tmp_path/'data_not_in_git').glob('run-*'))) == 1
    pcb.write_text('second')
    convert()
    output = original.parent/'original_converted'/pcb.name
    assert output.read_text() == 'second'
    output.unlink()
    convert()
    assert output.read_text() == 'second'
    output.write_text('hand edit')
    convert()
    assert output.read_text() == 'hand edit'
    pcb.write_text('third')
    with pytest.raises(RuntimeError, match='local changes'):
        convert()
    assert output.read_text() == 'hand edit'


def test_existing_eagle_conversion_adopted_from_publication_log(tmp_path, monkeypatch):
    original = tmp_path/'oomp_normalized/original'
    original.mkdir(parents=True)
    for name in ('working.brd', 'working.sch'):
        (original/name).write_text(name)
    rows = manifest(original, 'eagle')
    out = original.parent/'original_converted'
    out.mkdir()
    for name in ('working.kicad_pcb', 'working.kicad_pro', 'working.kicad_sch'):
        (out/name).write_text(name)
    ledger = tmp_path/'data_not_in_git/published_sha256.json'
    runner.save_json(ledger, {'original_converted': runner.inventory(out)})
    logs = tmp_path/'log'
    logs.mkdir()
    (logs/'run-old.log').write_text(''.join(f"[time] Verified {r['path']} | SHA-256 {r['sha256']}\n" for r in rows)
                                     + f'[time] Published {out}\n')
    monkeypatch.setattr(runner, 'convert_sources', Mock(side_effect=AssertionError('unnecessary import')))
    runner.run_action(tmp_path, 'convert')
    assert runner.load_json(ledger)['conversion_inputs']['files'] == {r['path']: r['sha256'] for r in rows}
    assert not list(ledger.parent.glob('run-*'))


def test_queue_checks_current_board_without_launching_worker_or_hashing_outputs(tmp_path, monkeypatch):
    board = tmp_path/'parts/oomp_project_sample'
    original = board/'oomp_normalized/original'
    original.mkdir(parents=True)
    (original/'working.kicad_pcb').write_text('native board')
    manifest(original, 'kicad')
    runner.run_action(board, 'convert')
    monkeypatch.setattr(runner, 'ROOT', tmp_path)
    monkeypatch.setattr('kicad_agents.board_checkpoints.BoardCheckpoints', Mock())
    monkeypatch.setattr(runner, 'inventory', Mock(side_effect=AssertionError('hashed outputs')))
    monkeypatch.setattr(runner.subprocess, 'run', Mock(side_effect=AssertionError('started worker')))
    assert runner.conversion_queue() == 0
    assert 'source unchanged' in next((board/'log').glob('convert-check-*.log')).read_text()
    ledger = board/'data_not_in_git/published_sha256.json'
    runner.save_json(ledger, {**runner.load_json(ledger), 'conversion_needs_checkpoint': True})
    checkpoints = Mock()
    checkpoints.record.side_effect = lambda board, on_saved: on_saved()
    monkeypatch.setattr('kicad_agents.board_checkpoints.BoardCheckpoints', lambda root: checkpoints)
    assert runner.conversion_queue() == 0
    assert checkpoints.record.call_count == 1
    assert runner.load_json(ledger)['conversion_needs_checkpoint'] is False


def test_conversion_queue_runs_in_order_and_keeps_separate_logs(tmp_path, monkeypatch, capsys):
    for name in ('b', 'a'):
        original = tmp_path/f'parts/oomp_project_{name}/oomp_normalized/original'
        original.mkdir(parents=True)
        (original/'working.kicad_pcb').write_text(name)
        manifest(original, 'kicad')
    monkeypatch.setattr(runner, 'ROOT', tmp_path)
    monkeypatch.setattr('kicad_agents.board_checkpoints.BoardCheckpoints', Mock())
    monkeypatch.setattr(runner.subprocess, 'Popen', Mock(side_effect=AssertionError('spawned a worker')))
    assert runner.conversion_queue() == 0
    terminal = capsys.readouterr().out
    assert terminal.index('Board: oomp_project_a') < terminal.index('Finished in') < terminal.index('Board: oomp_project_b')
    for name in ('a', 'b'):
        board = tmp_path/f'parts/oomp_project_{name}'
        log, = (board/'log').glob('run-*.log')
        content = log.read_text(encoding='utf-8')
        assert f'Board: {board.name}' in content and 'with exit code 0' in content
        assert (board/'oomp_normalized/original_converted/working.kicad_pcb').read_text() == name
