import json
import sys
from types import SimpleNamespace

import pytest
import yaml

from boards.definitions.sources.working import checksum
from boards.ingestion.audit.promotion.working import check_files
from boards.ingestion.publish import working as publisher
from boards.ingestion.publish.resume import working as resume


def example(root):
    board = root/"parts/oomp_project_github_demo"
    base = board/"oomp_normalized"
    original = base/"original"
    original.mkdir(parents=True)
    (original/"working.brd").write_text("original")
    files = {"working.brd": checksum(original/"working.brd")}
    manifest = dict(format="eagle",files=[dict(path=p,sha256=v) for p,v in files.items()])
    for path in (original,root/"config/part_details"/board.name/"original"):
        path.mkdir(parents=True,exist_ok=True)
        (path/"source_manifest.yaml").write_text(yaml.safe_dump(manifest))
    for path in (board,root/"parts_source"/board.name):
        path.mkdir(parents=True,exist_ok=True)
        (path/"working.yaml").write_text("metadata: 1\n")
    (board/"README.md").write_text("published")
    saved = {"README.md":checksum(board/"README.md"),"conversion_inputs":dict(format="eagle",files=files)}
    for folder,names in resume.REQUIRED.items():
        saved[folder] = {}
        for name in names:
            path = base/folder/name
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(b"published")
            saved[folder][name] = checksum(path)
    coverage = base/"presentation/coverage.json"
    coverage.write_text(json.dumps(dict(board_sha256=saved["original_converted"]["working.kicad_pcb"])))
    saved["presentation"]["coverage.json"] = checksum(coverage)
    (board/"data_not_in_git").mkdir()
    (board/"data_not_in_git/published_sha256.json").write_text(json.dumps(saved))
    return board,manifest


def test_preflight_finds_local_files_changes_and_missing_files(tmp_path):
    board, manifest = example(tmp_path)
    groups,issues = check_files(board,manifest)
    assert not issues and all(groups.values())
    base = board/"oomp_normalized"
    (base/"oomp/working.kicad_pcb").write_text("my edit")
    (base/"presentation/ibom.html").unlink()
    (base/"presentation/my_notes.txt").write_text("manual")
    (board/"README.md").write_text("editorial")
    _,issues = check_files(board,manifest)
    assert set(issues)=={"changed oomp/working.kicad_pcb","missing presentation/ibom.html",
                         "unrecorded presentation/my_notes.txt","changed README.md"}
    assert (base/"presentation/my_notes.txt").read_text()=="manual"


def test_array_receipt_preserves_verified_via_evidence(tmp_path):
    original = tmp_path/"original"
    original.mkdir()
    board = original/"working.brd"
    board.write_text('<eagle><drawing><board><signals><signal><via extent="1-16" x="2" y="3"/>'
                     '</signal></signals></board></drawing></eagle>')
    digest = checksum(board)
    manifest = dict(format="eagle",files=[dict(path="working.brd",sha256=digest)],
                    eagle_via_array=dict(vias=1,sha256=digest))
    path = original/"source_manifest.yaml"
    path.write_text(yaml.safe_dump(manifest))
    assert resume.recorded_inputs(tmp_path)["eagle_via_array"]==manifest["eagle_via_array"]
    manifest["eagle_via_array"]["vias"]=2
    path.write_text(yaml.safe_dump(manifest))
    with pytest.raises(ValueError, match="changed"):
        resume.recorded_inputs(tmp_path)


def test_export_only_retry_requires_current_workbook_sources_and_outputs(tmp_path,monkeypatch):
    board,_ = example(tmp_path)
    record = dict(metadata=1)
    monkeypatch.setattr(resume,"current_workbook",lambda _:False)
    assert not resume.ready_for_exports(board,record)
    monkeypatch.setattr(resume,"current_workbook",lambda _:True)
    assert resume.ready_for_exports(board,record)
    assert not resume.ready_for_exports(board,dict(metadata=2))
    base = board/"oomp_normalized"
    (base/"presentation/images/pcb_studio.png").write_bytes(b"changed")
    assert not resume.ready_for_exports(board,record)
    (base/"original/working.brd").write_text("changed")
    with pytest.raises(ValueError,match="Source hash mismatch"):
        resume.ready_for_exports(board,record)


def test_reserve_stops_without_burning_a_receipt(tmp_path,monkeypatch,capsys):
    monkeypatch.setattr(publisher,"STATE",tmp_path)
    monkeypatch.setattr(publisher,"candidates",lambda:[("oomp_project_github_demo","abc")])
    monkeypatch.setattr(publisher.shutil,"disk_usage",lambda root:SimpleNamespace(free=2**30))
    monkeypatch.setattr(sys,"argv",["publish","--full","--reserve-gib","2"])
    monkeypatch.setattr(publisher,"build_one",lambda *args:pytest.fail("Started a board"))
    assert publisher.main()==3
    assert not (tmp_path/"builds.jsonl").exists()
    assert "1.00 GiB free" in capsys.readouterr().err


def test_first_export_retry_is_opt_in_and_rebuild_first_wins(tmp_path,monkeypatch):
    board,_ = example(tmp_path)
    monkeypatch.setattr(publisher,"STATE",tmp_path)
    monkeypatch.setattr(publisher,"ROOT",tmp_path)
    monkeypatch.setattr(publisher,"candidates",lambda:[(board.name,"abc")])
    monkeypatch.setattr(publisher,"verified_input",lambda *args:(None,dict(metadata=1)))
    monkeypatch.setattr(resume,"current_workbook",lambda _:True)
    calls=[]
    monkeypatch.setattr(publisher,"build_one",lambda *args,**kw:calls.append(kw))
    for args in (["--resume"],[],["--resume","--rebuild-first",board.name]):
        monkeypatch.setattr(sys,"argv",["publish","--full",*args])
        assert publisher.main()==0
    assert calls==[dict(resume_exports=True),{},{}]
