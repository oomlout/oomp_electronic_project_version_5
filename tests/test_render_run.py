import argparse
import errno
import json
from pathlib import Path

import pytest
from PIL import Image

from boards.build.render_run import worker, working
from kicad_agents.oomp_assembly import file_hash


@pytest.fixture
def repo(tmp_path, monkeypatch):
    root = tmp_path / "project"
    monkeypatch.setattr(working, "ROOT", root)
    monkeypatch.setattr(worker, "ROOT", root)
    monkeypatch.setattr(worker, "preflight", lambda requested: "CUDA")
    return root


def make_board(name):
    board = working.board_path("oomp_project_" + name)
    pcb, matches = board / working.PCB, board / working.MATCHES
    pcb.parent.mkdir(parents=True)
    pcb.write_text('(kicad_pcb (footprint "test" (at 1 2) (layer "F.Cu") '
                   '(property "Reference" "R1") (property "Value" "DNP") (uuid "abc")))')
    matches.parent.mkdir()
    matches.write_text(json.dumps({"pcb_sha256": file_hash(pcb), "references": {
        "R1": {"accepted": True, "status": "matched", "oomp_id": "electronic_test"}}}))
    (board / "README.md").write_text("keep")
    return board


def discover(force=False, limit=None):
    return working.discover(argparse.Namespace(board=None, dry_run=True, force=force, limit=limit, device="AUTO"))


def png(path, color="red"):
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (32, 24), color).save(path)
    return path


def snapshot(root):
    return {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in root.rglob("*") if p.is_file()}


def test_discovery_joins_exact_ids_and_rechecks_disk(repo):
    a = make_board("a")
    b = make_board("ab")
    c = make_board("c")
    (repo / "config/part_details/oomp_project_d").mkdir(parents=True)
    png(a / working.IMAGE)
    png(b / working.IMAGE).write_bytes(b"broken")
    (c / working.PCB).write_text("changed")
    before = snapshot(repo)
    plan = discover()
    assert plan["verified"] == 1
    assert [job["id"] for job in plan["jobs"]] == ["oomp_project_ab"]
    assert [job["id"] for job in plan["blocked"]] == ["oomp_project_c", "oomp_project_d"]
    assert discover(force=True, limit=1)["jobs"][0]["id"] == "oomp_project_a"
    assert snapshot(repo) == before
    png(b / working.IMAGE)
    assert not discover()["jobs"]
    make_board("e")
    assert discover()["jobs"][0]["id"] == "oomp_project_e"


def test_worker_isolates_failures_and_writes_only_finished_png(repo, tmp_path, monkeypatch):
    a, b = make_board("a"), make_board("b")
    png(a / working.IMAGE)
    before = snapshot(repo)
    folder = tmp_path / "run"
    folder.mkdir()
    calls = []

    def render(work, device):
        assert work.parent == folder and device == "CUDA"
        component, = json.loads((work / "data/generated_data/project.json").read_bytes())["components"]
        assert component["oomp"]["oomp_id"] == "electronic_test"
        assert component["pcb"]["value"] == "DNP"
        calls.append(work)
        if len(calls) == 1:
            png(work / "pcb_studio.png", "blue")
            raise RuntimeError("Blender failed")
        worker.save_json(work / "data/blender/coverage.json", {"counts": {"placed": 0}})
        return png(work / "pcb_studio.png"), (32, 24)

    monkeypatch.setattr(worker, "render", render)
    assert worker.run(folder, discover(force=True)) == 1
    assert len(set(calls)) == 2 and not any(p.exists() for p in calls)
    after = snapshot(repo)
    after.pop(b / working.IMAGE)
    assert after == before
    outcomes = [json.loads(line) for line in (folder / "results.jsonl").read_text().splitlines()]
    assert [r["status"] for r in outcomes] == ["failed", "rendered"]
    assert outcomes[1]["sha256"] == file_hash(b / working.IMAGE)
    assert not discover()["jobs"]


@pytest.mark.parametrize("change", [working.PCB, working.MATCHES, working.IMAGE])
def test_copy_back_refuses_concurrent_change(repo, tmp_path, change):
    board = make_board("a")
    png(board / working.IMAGE)
    job, = discover(force=True)["jobs"]
    (board / change).write_bytes(b"another process")
    before = snapshot(repo)
    with pytest.raises(ValueError, match="changed"):
        worker.publish(job, png(tmp_path / "render.png"))
    assert snapshot(repo) == before


@pytest.mark.parametrize("exists", [True, False])
def test_cross_volume_replacement_and_invalid_output(repo, tmp_path, monkeypatch, exists):
    board = make_board("a")
    target = board / working.IMAGE
    if exists:
        png(target)
    job, = discover(force=True)["jobs"]
    source = png(tmp_path / "render.png", "blue")
    with pytest.raises(ValueError, match="dimensions"):
        working.check_png(source, (1200, 900))
    replace = Path.replace

    def cross_volume(path, dest):
        if path == source:
            raise OSError(errno.EXDEV, "another volume")
        return replace(path, dest)

    monkeypatch.setattr(Path, "replace", cross_volume)
    assert worker.publish(job, source) == ("rendered", file_hash(source))
    assert list(target.parent.iterdir()) == [target]
    assert target.read_bytes() == source.read_bytes()


def test_failed_transfer_restores_destination(repo, tmp_path, monkeypatch):
    target = png(make_board("a") / working.IMAGE)
    previous = file_hash(target)
    source = png(tmp_path / "out.png", "blue")
    original = Path.open

    class InterruptWrite:
        def __init__(self, stream):
            self.stream = stream

        def __enter__(self):
            return self

        def __exit__(self, *args):
            self.stream.close()

        def __getattr__(self, key):
            return getattr(self.stream, key)

        def write(self, data):
            self.stream.write(data[:10])
            self.write = self.stream.write
            raise OSError("interrupted")

    def partial(path, *args, **kwargs):
        stream = original(path, *args, **kwargs)
        return InterruptWrite(stream) if args == ("r+b",) else stream

    monkeypatch.setattr(Path, "open", partial)
    with pytest.raises(OSError, match="interrupted"):
        worker.copy_across_volumes(source, target, previous, file_hash(source))
    assert file_hash(target) == previous


def test_gpu_backend_passed_to_studio(tmp_path, monkeypatch):
    monkeypatch.setattr(worker, "check_tools", lambda: "blender")
    monkeypatch.setattr(worker, "blender_executable", lambda: "blender")
    monkeypatch.setattr(worker, "export_assembly", lambda *args: None)
    calls = []

    def blender(command, timeout):
        calls.append(command)
        return "OOMP_DEVICE OPTIX test GPU"

    monkeypatch.setattr(worker, "run_checked", blender)
    worker.render(tmp_path, worker.preflight("AUTO"))
    assert calls[0][-1] == "AUTO"
    assert calls[1][-2:] == ["--cycles-device", "OPTIX"]
    assert str(tmp_path / "pcb_studio.png") in calls[1]


def test_untrusted_queue_cannot_redirect_output(repo):
    with pytest.raises(ValueError):
        working.board_path("oomp_project_x/../../elsewhere")
