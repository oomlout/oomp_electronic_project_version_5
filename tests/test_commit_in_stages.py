from pathlib import Path
import shutil
import subprocess

import pytest


SCRIPT = Path(__file__).resolve().parents[1] / "action_commit_in_stages.ps1"


@pytest.mark.parametrize("shell", ["powershell.exe", "pwsh.exe"])
def test_batch_sync_preserves_git_paths(tmp_path, shell, monkeypatch):
    if not shutil.which(shell) or not shutil.which("git"):
        pytest.skip(f"Requires Git and {shell}")

    # Keep the script's commits and pushes inside the temporary directory.
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", "NUL")
    monkeypatch.setenv("GIT_ALLOW_PROTOCOL", "file")
    remote = tmp_path / "remote.git"
    repo = tmp_path / "work"
    repo.mkdir()

    def git(*args):
        return subprocess.check_output(
            ["git", *args], cwd=repo, stdin=subprocess.DEVNULL, stderr=subprocess.PIPE,
        )

    git("init", "--bare", str(remote))
    git("init", "-b", "main")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.invalid")
    git("remote", "add", "origin", str(remote))
    deleted = repo / "old[1].kicad_mod"
    deleted.write_bytes(b"old")
    git("add", ".")
    git("commit", "-m", "base")
    deleted.unlink()

    staged = repo / "staged [\u03bc].kicad_mod"
    stale = repo / "vanished.kicad_mod"
    staged.write_bytes(b"staged")
    stale.write_bytes(b"temporary")
    git("add", ".")
    stale.unlink()
    footprint = repo / "#I\ufffdC#0.kicad_mod"
    footprint.write_bytes(b"footprint")

    monkeypatch.setenv("SYNC_SCRIPT", str(SCRIPT))
    result = subprocess.run(
        [shell, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command",
         "[Console]::OutputEncoding = [Text.Encoding]::GetEncoding(437)\n"
         "& $env:SYNC_SCRIPT -BatchSize 2"],
        cwd=repo, stdin=subprocess.DEVNULL, capture_output=True,
    )
    assert result.returncode == 0, result.stderr
    assert b"Skipping stale path: vanished.kicad_mod" in result.stdout
    for path in (footprint, staged):
        assert git("--git-dir", str(remote), "show", f"main:{path.name}") == path.read_bytes()
    assert git("status", "--porcelain") == b""
    assert git("rev-parse", "HEAD") == git("--git-dir", str(remote), "rev-parse", "main")
