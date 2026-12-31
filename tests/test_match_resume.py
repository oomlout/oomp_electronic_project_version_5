import subprocess
from unittest.mock import Mock

import pytest

import action_run_normalized_eagle as runner
from boards.build.matches.reset.working import request


def test_pending_match_consumed_only_after_success(tmp_path, monkeypatch):
    board = tmp_path / "parts/oomp_project_example"
    report = board / "oomp_normalized/oomp/matches.json"
    runner.save_json(report, {"old": True})
    assert request(board)
    assert not request(board)
    pending = board / "data_not_in_git" / runner.MATCH_PENDING
    assert not runner.match_is_current(board, None)
    action = Mock(side_effect=RuntimeError("interrupted"))
    monkeypatch.setattr(runner, "build_action", action)
    with pytest.raises(RuntimeError, match="interrupted"):
        runner.run_action(board, "match")
    assert pending.exists() and runner.load_json(report) == {"old": True}
    action.side_effect = None
    runner.run_action(board, "readme")
    assert pending.exists()
    runner.run_action(board, "match")
    assert not pending.exists()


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
    assert not list(runs.glob('run-*'))
    assert (runs/'analysis/workbook/data/generated_data/project.json').is_file()
    assert not (runs/'analysis/cache').exists()
    # The saved workbook predates the skip check and already has fingerprints.
    (board/'working.yaml').write_text('name: example\nproject_match_blocked: {U1: review}\n')
    assert not runner.match_is_current(board, runner.FileHashes())
    (board/'working.yaml').write_text('name: example\n')
    schematic.write_text('(kicad_sch (version 20240108) (uuid changed))')
    assert not runner.match_is_current(board, runner.FileHashes())
    schematic.write_text('(kicad_sch (version 20240108))')
    old_index = runner.COMPONENT_INDEX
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
    assert not list(runs.glob('run-*'))

    original = normalized/'original'
    original.mkdir()
    (original/'source_manifest.yaml').write_text('{}')
    unconverted = tmp_path/'parts/oomp_project_unconverted'
    (unconverted/'oomp_normalized/original').mkdir(parents=True)
    (unconverted/'oomp_normalized/original/source_manifest.yaml').write_text('{}')
    with monkeypatch.context() as local:
        local.setattr(runner, 'ROOT', tmp_path)
        assert runner.match_queue('match', None) == 0
    reports = tmp_path/'build/normalized_match'
    result = runner.load_json(reports/'build_result.json')
    assert result['counts'] == {'current': 1, 'skipped': 1}
    reused, skipped = result['jobs']
    assert all((tmp_path/path).is_file() for path in reused['outputs'])
    assert skipped['project'] == unconverted.name
    assert skipped['reason'] == 'Run action_convert_only.bat first'
    review = runner.load_json(reports/'quick_wins.json')
    assert review['completed_boards_by_stage'] == {'match': 1}
    log, = (board/'log').glob('run-*.log')
    assert 'Skipped matching' in log.read_text(encoding='utf-8')
    assert not list(runs.glob('run-*'))


def test_match_publication_without_local_ledger(tmp_path, monkeypatch):
    monkeypatch.setattr(runner, 'ROOT', tmp_path)
    board = tmp_path/'parts/oomp_project_example'
    normalized = board/'oomp_normalized'
    run = board/'data_not_in_git/run-example'
    for name in runner.MATCH_OUTPUTS:
        runner.save_json(normalized/name, {'result': 'committed'})
        runner.save_json(run/'publish'/name, {'result': 'regenerated'})

    def git(*args):
        subprocess.run(['git', *args], cwd=tmp_path, check=True, capture_output=True, stdin=subprocess.DEVNULL)

    git('init', '-q')
    git('config', 'core.autocrlf', 'false')
    git('add', str(normalized))
    git('-c', 'user.name=Test', '-c', 'user.email=test@example.com', '-c', 'commit.gpgsign=false',
        'commit', '-qm', 'Saved match results')

    edited = normalized/runner.MATCH_OUTPUTS[-1]
    runner.save_json(edited, {'result': 'local edit'})
    with pytest.raises(RuntimeError, match='Existing output has local changes'):
        runner.publish_outputs(board, run, runner.MATCH_OUTPUTS)
    assert runner.load_json(edited) == {'result': 'local edit'}
    assert runner.load_json(normalized/runner.MATCH_OUTPUTS[0]) == {'result': 'committed'}

    git('restore', '--', str(edited))
    runner.publish_outputs(board, run, runner.MATCH_OUTPUTS)
    assert all(runner.load_json(normalized/name) == {'result': 'regenerated'} for name in runner.MATCH_OUTPUTS)
