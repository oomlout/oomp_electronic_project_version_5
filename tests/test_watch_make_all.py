"""Exercise watcher publication without running Git or the actual board queue."""

import os

import pytest

from boards.build import working as make
from boards.build.commit import working as commit


@pytest.mark.parametrize("status", [0, 1, "exception", "stopped", "late_stop", "sync_error"])
def test_watcher_final_step(tmp_path, monkeypatch, status):
    calls = []
    monkeypatch.setattr(make, "ROOT", tmp_path)
    monkeypatch.setattr("sys.argv", ["make", "all", "--skip-render", "--commit-in-stages"])

    def build(root, **options):
        calls.append("build")
        if status == "exception":
            raise RuntimeError("catalogue error")
        if status == "stopped":
            raise make.monitor.StopRequested
        if status == "late_stop":
            (root / f"data_not_in_git/make_all/stop-{os.getpid()}").touch()
        return 0 if isinstance(status, str) else status

    def sync(root, log):
        assert (root / "data_not_in_git/make_all/worker.pid").is_file()
        calls.append("sync")
        return 3 if status == "sync_error" else 0

    monkeypatch.setattr(make, "build_all", build)
    monkeypatch.setattr(commit, "sync", sync)
    result = make.main()
    if status in ("stopped", "late_stop"):
        assert result == 130 and calls == ["build"]
    else:
        assert result == {"sync_error": 3, "exception": 1}.get(status, status)
        assert calls == ["build", "sync"]
    assert not (tmp_path / "data_not_in_git/make_all/worker.pid").exists()


@pytest.mark.skipif(os.name != "nt", reason="Windows launcher")
def test_powershell_sync_uses_checkout_and_reports_failure(tmp_path):
    messages = []
    script = tmp_path / "action_commit_in_stages.ps1"
    script.write_text(
        'param([string]$StopFile)\n'
        'if ($StopFile -notlike "*stop-*") { exit 8 }\n'
        'Write-Host "Batch 1 fixture"\n'
        'Set-Content -LiteralPath fixture.txt -Value "called"\n'
        'exit 7\n', encoding="ascii",
    )
    with make.monitor.session(tmp_path):
        assert commit.sync(tmp_path, messages.append) == 7
    assert (tmp_path / "fixture.txt").is_file()
    assert "Batch 1 fixture" in messages
    assert "exit code 7" in messages[-1]
