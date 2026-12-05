import subprocess

import pytest

from kicad_agents import board_checkpoints as checkpoints


def git(directory, *args):
    return subprocess.check_output(['git', *args], cwd=directory, input=b'', stderr=subprocess.PIPE).decode().strip()


def repository(tmp_path):
    remote = tmp_path/'remote.git'
    repo = tmp_path/'checkout'
    git(tmp_path, 'init', '--bare', '-b', 'main', str(remote))
    git(tmp_path, 'init', '-b', 'main', str(repo))
    git(repo, 'config', 'user.name', 'Board Test')
    git(repo, 'config', 'user.email', 'test@example.org')
    (repo/'.gitignore').write_text('**/log/\n**/data_not_in_git/\n')
    git(repo, 'add', '.gitignore')
    git(repo, 'commit', '-m', 'Initial')
    git(repo, 'remote', 'add', 'origin', str(remote))
    git(repo, 'push', 'origin', 'main')
    return repo, remote


def board(repo, name):
    directory = repo/'parts'/('oomp_project_' + name)
    directory.mkdir(parents=True)
    (directory/'README.md').write_text(name)
    return directory


def test_board_snapshots_survive_restarts_and_preserve_unrelated_work(tmp_path, monkeypatch):
    monkeypatch.setattr(checkpoints, 'BATCH_SIZE', 2)
    repo, remote = repository(tmp_path)
    start = git(remote, 'rev-parse', 'main')
    a, b = board(repo, 'a'), board(repo, 'b')
    (a/'log').mkdir()
    (a/'log/run.log').write_text('private')
    (repo/'notes').write_text('unrelated')
    git(repo, 'add', 'notes')
    publisher = checkpoints.BoardCheckpoints(repo)
    publisher.record(a)
    publisher.record(a)
    assert len(publisher.pending()) == 1
    assert git(remote, 'rev-parse', 'main') == start
    (a/'README.md').write_text('later unfinished change')
    checkpoints.BoardCheckpoints(repo).record(b)
    assert git(remote, 'show', 'main:parts/oomp_project_a/README.md') == 'a'
    assert git(remote, 'rev-list', '--count', 'main') == '2'
    assert git(repo, 'diff', '--cached', '--name-only') == 'notes'
    assert git(repo, 'diff', '--name-only') == 'parts/oomp_project_a/README.md'
    assert git(remote, 'ls-tree', '-r', '--name-only', 'main').splitlines() == [
        '.gitignore', 'parts/oomp_project_a/README.md', 'parts/oomp_project_b/README.md']
    assert not publisher.pending()


def test_failed_push_retries_same_commit(tmp_path, monkeypatch):
    monkeypatch.setattr(checkpoints, 'BATCH_SIZE', 2)
    repo, remote = repository(tmp_path)
    publisher = checkpoints.BoardCheckpoints(repo)
    publisher.record(board(repo, 'a'))
    git(repo, 'remote', 'set-url', '--push', 'origin', str(tmp_path/'unavailable'))
    with pytest.raises(RuntimeError, match='push'):
        publisher.record(board(repo, 'b'))
    commit = git(repo, 'rev-parse', 'main')
    assert len(publisher.pending()) == 2
    git(repo, 'remote', 'set-url', '--push', 'origin', str(remote))
    checkpoints.BoardCheckpoints(repo).resume()
    assert git(remote, 'rev-parse', 'main') == commit
    assert git(repo, 'rev-list', '--count', 'main') == '2'
    assert not publisher.pending()


def test_production_threshold_across_launches(tmp_path):
    repo, remote = repository(tmp_path)
    publisher = checkpoints.BoardCheckpoints(repo)
    publisher.record(board(repo, '1'))
    tree, = publisher.pending().values()
    # Seed the equivalent of 98 more saved board folders in one ref transaction.
    commands = ''.join(f'create {checkpoints.PENDING}oomp_project_{i} {tree}\n' for i in range(2, 100))
    publisher.git('update-ref', '--stdin', data=commands.encode())
    checkpoints.BoardCheckpoints(repo).resume()
    assert len(publisher.pending()) == 99
    assert git(remote, 'rev-list', '--count', 'main') == '1'
    publisher.record(board(repo, '100'))
    assert len(git(remote, 'ls-tree', 'main:parts').splitlines()) == 100
    publisher.record(board(repo, '101'))
    assert git(remote, 'rev-list', '--count', 'main') == '2'
    assert len(publisher.pending()) == 1
