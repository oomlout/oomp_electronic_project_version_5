from hashlib import sha256
from io import BytesIO
from pathlib import Path

import pytest
from boards.definitions.working import read, save, update_inputs
from boards.ingestion.reconcile import working as worker
from kicad_agents.project_import_helpers import (
    _candidate, _assign_board_names, append_project_record, build_project_record
)


def test_reconcile_only_confirmed_missing_paths(tmp_path, monkeypatch):
    queue = tmp_path / "queue.yaml"
    queue.write_text('repositories:\n  - rank: 1\n    full_name: "demo/Lamp"\n'
                     '    default_branch: main\n    url: https://github.com/demo/Lamp\n'
                     '    status: "TODO"\n')
    entry = read(queue)["repositories"][0]
    names = {f"{base}.{ext}":f"{base}.{ext}" for base in ("light","dark") for ext in ("brd","sch")}
    selected = [_candidate(name,names) for name in names if name.endswith(".brd")]
    _assign_board_names(selected)
    config = tmp_path / "config"
    path = append_project_record("demo",build_project_record(entry,selected[:1]),config)
    folder = path.parent / "original"
    folder.mkdir()
    raw = b"<eagle>\r\n"
    files = []
    for ext in ["brd","sch"]:
        name = f"working.{ext}"
        (folder/name).write_bytes(raw)
        files.append(dict(path=name,sha256=sha256(raw).hexdigest()))
    save(folder/"source_manifest.yaml",dict(files=files,format="eagle",upstream_design="light"))
    update_inputs(path,dict(source=dict(files=[f["path"] for f in files],format="eagle")))
    before = path.read_bytes()
    inspection = dict(repository=entry["full_name"],url=entry["url"],default_branch="main",
                      selected_boards=selected,board_file_count=2,commit="f"*40,
                      review_required=False,ambiguous=[],excluded_boards=[],ingestion_status="ready")
    args = dict(config=config,queue=queue,state=tmp_path)
    with pytest.raises(ValueError,match="Expected additions"):
        worker.reconcile(inspection, [], **args)
    monkeypatch.setattr(worker,"urlopen",lambda *args,**kwargs: BytesIO(b"changed"))
    with pytest.raises(ValueError,match="Upstream differs"):
        worker.reconcile(inspection, ["dark.brd"], **args)
    assert "TODO" in queue.read_text()
    monkeypatch.setattr(worker,"urlopen",lambda *args,**kwargs: BytesIO(b"<eagle>\n"))
    result = read(worker.reconcile(inspection, ["dark.brd"], **args))
    assert result["boards_verified"][0]["files"][0]["comparison"] == "line_endings_only"
    assert [b["path"] for b in result["boards_added"]] == ["dark.brd"]
    assert read(Path(result["definition_file"]))["project_file_path"] == "dark"
    assert path.read_bytes() == before and "ADDED" in queue.read_text()
