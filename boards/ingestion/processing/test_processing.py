"""Run against isolated fixture boards only. Never invoke Git or KiCad."""
import os
from pathlib import Path
import subprocess
import pytest

from boards.ingestion.processing import working as w
from boards.ingestion.processing.sync import Sync


def test_refresh_legacy_match_once(tmp_path, monkeypatch):
    monkeypatch.setattr(w, 'ROOT', tmp_path)
    row = dict(id='oomp_project_github_fixture', manifest='abc')
    path = tmp_path / 'parts' / row['id'] / 'oomp_normalized/oomp/matches.json'
    w.put(path, {})
    saved = dict(row, status='ok', matches=w.checksum(path))
    assert not w.current(row, saved, None)
    assert w.current(row, dict(saved, component_format=w.FORMAT), None)


def test_live_stages(tmp_path, monkeypatch, capsys):
    def stage(row, receipt):
        print('Reading PCB')
        print('Warning during extraction', file=w.sys.stderr)
        output = capsys.readouterr()
        assert 'Reading PCB' in output.out
        assert 'Warning during extraction' in output.err
        return {'matches': 'example'}

    monkeypatch.setattr(w, 'process', stage)
    row = dict(id='oomp_project_github_test', key='abc', manifest='def')
    assert w.execute(tmp_path, row, None, False)['status'] == 'ok'
    detail = (tmp_path / 'abc.log').read_text()
    assert 'Reading PCB' in detail and 'Warning during extraction' in detail
    line = w.progress('match', 125, dict(ok=4, error=1, skipped=3), [20, 40])
    assert '5/125 (4.0%)' in line and '120 left' in line
    assert '120.0 boards/h' in line and '1h 00m 00s' in line


def test_passes(tmp_path, monkeypatch):
    rows = [dict(id=f'oomp_project_github_test_{i}', key=str(i), manifest='abc', format='kicad')
            for i in range(206)]
    calls, pushes = [], []

    def fake_process(row, receipt):
        calls.append((row['key'], receipt is None))
        if row['key'] == '2':
            raise ValueError('bad source')
        board = tmp_path / 'parts' / row['id']
        cad = board / 'oomp_normalized/oomp'
        if receipt is None:
            w.put(cad / 'matches.json', {})
            return dict(matches=w.checksum(cad / 'matches.json'))
        w.put(cad / 'validation.json', {})
        for name in ('README.md', 'README_AI.md'):
            w.put(board / name, 'test')
        return dict(validation=w.checksum(cad / 'validation.json'))

    def fake_launch(root, board_list, stop):
        ids = board_list.read_text().splitlines()
        assert 'oomp_project_github_test_2' not in ids
        pushes.append((board_list.parent.name, len(ids)))
        return 0

    monkeypatch.setattr(w, 'ROOT', tmp_path)
    monkeypatch.setattr(w, 'OUT', tmp_path / 'processing')
    monkeypatch.setattr(w, 'SITE', tmp_path / 'intake')
    monkeypatch.setattr(w, 'queue', lambda: rows)
    monkeypatch.setattr(w, 'process', fake_process)
    monkeypatch.setattr(w, 'index', lambda: None)
    monkeypatch.setattr(w, 'RESERVE', 0)
    monkeypatch.setenv('KICAD_STABLE_CLI', __file__)
    monkeypatch.setattr(w, 'Sync', lambda *args: Sync(*args, check=lambda root: False, run=fake_launch))
    assert w.main(['--dry-run']) == 0
    assert not w.OUT.exists() and not calls and not pushes
    assert w.main([]) == 1
    assert pushes == [(phase, n) for phase in ('match', 'build') for n in (100, 100, 5)]
    assert len(calls) == 411 and calls[205][1] and not calls[206][1]
    pushes.clear()
    calls.clear()
    assert w.main([]) == 1
    assert not pushes and not calls
    assert w.main(['--retry-failed']) == 1
    assert not pushes and calls == [('2', True)]
    (tmp_path / 'parts' / rows[0]['id'] / 'oomp_normalized/oomp/matches.json').unlink()
    monkeypatch.setattr(w, 'RESERVE', 2**64)
    assert w.main(['--limit', '1']) == 130
    monkeypatch.setattr(w, 'RESERVE', 0)
    assert w.main(['--limit', '1', '--match-only', '--no-sync']) == 0
    assert calls[-1] == ('0', True) and not pushes


def test_deferred_milestones(tmp_path):
    stop = tmp_path / 'stop'
    area = tmp_path / 'match'
    attempts = []
    def retry(busy, code):
        def launch(*args):
            attempts.append(code)
            return code
        sync = Sync(tmp_path, area, print, check=lambda root: busy, run=launch)
        for i in range(100):
            sync.add(dict(status='ok', id=str(i), finished='1', sync=True))
        sync.flush(stop)
        return len(sync.todo)
    assert retry(True, 0) == retry(False, 1) == 100
    assert retry(False, 0) == retry(False, 0) == 0
    assert attempts == [1, 0]


@pytest.mark.skipif(os.name != 'nt', reason='Windows PowerShell')
def test_scoped_script(tmp_path):
    # No executable lookup in the child. A PowerShell function handles all Git calls.
    script = (Path(__file__).resolve().parents[3] / 'action_commit_in_stages.ps1')
    board = 'oomp_project_github_test_1'
    (tmp_path / 'boards.txt').write_text(board + '\n')
    selected = [f'config/part_details/{board}/working.yaml',
                f'parts/{board}/oomp_normalized/oomp/a [b].json',
                f'parts/{board}/README_AI.md', 'report/matching_coverage.md']
    others = ['other.txt', f'parts/{board}/manual.md', 'parts/oomp_project_github_test_11/README.md']
    for name in selected + others:
        w.put(tmp_path / name, 'test')
    (tmp_path / 'changes').write_text('\0'.join(selected + others) + '\0')
    wrapper = r"""
$env:Path=''
function global:git {
    $global:LASTEXITCODE=0
    Add-Content -Path calls -Value ($args -join ' ')
    switch ($args[0]) {
        'branch' { 'main' }
        'rev-parse' { '.git' }
        'ls-files' { [IO.File]::ReadAllText("$pwd\changes") }
        'diff' { "staged.txt" + [char]0 }
        'commit' {
            $path = ($args | Where-Object { $_ -like '--pathspec-from-file=*' }) -replace '^--pathspec-from-file=', ''
            [IO.File]::Copy($path, "$pwd\specs")
        }
    }
}
& $env:SCRIPT_PATH -BoardList .\boards.txt
exit $LASTEXITCODE
"""
    child = subprocess.run(['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-Command', wrapper],
                           env=dict(os.environ, SCRIPT_PATH=str(script)), cwd=tmp_path,
                           stdin=subprocess.DEVNULL, capture_output=True, text=True)
    assert child.returncode == 0, child.stdout + child.stderr
    commands = (tmp_path / 'calls').read_text()
    assert 'reset' not in commands and 'commit --only' in commands and 'push origin main' in commands
    assert set((tmp_path / 'specs').read_bytes().decode().rstrip('\0').split('\0')) == {
        ':(literal)' + p for p in selected}
