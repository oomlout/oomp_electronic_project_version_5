import json
import sys

import pytest

from boards.ingestion.publish import working as worker
from boards.ingestion.status.working import snapshot
from kicad_agents.project_import_helpers import write_yaml


def receipts(path, *records):
    with path.open("a", encoding="utf8") as stream:
        for row in records:
            print(json.dumps(row), file=stream)


def test_source_audit_separates_ids_from_distinct_board_bytes(tmp_path, monkeypatch):
    from boards.ingestion.sources import working as sources
    from boards.ingestion.status.working import check_sources
    keys = ["oomp_project_github_" + name for name in ("one","two","three")]
    monkeypatch.setattr(sources,"packets",lambda:["packet"])
    monkeypatch.setattr(sources,"find_definition",lambda packet,key:tmp_path/key/"working.yaml")
    def read(path):
        if path=="packet":
            return dict(boards_added=keys,commit="revision")
        digest="different" if path.parent.parent.name==keys[2] else "same"
        return dict(files=[dict(path="working.brd",sha256=digest)])
    monkeypatch.setattr(sources,"read",read)
    monkeypatch.setattr(worker,"candidates",lambda:dict.fromkeys(keys,"revision"))
    monkeypatch.setattr(worker,"verified_input",lambda key,rev:(
        tmp_path/key/"working.yaml",dict(source=dict(files=["working.brd"],format="eagle"))))
    audit=check_sources()
    assert not audit["issues"]
    assert audit["summary"]["verified"]==3
    assert audit["summary"]["distinct_pcb_hashes"]==2
    assert audit["identical_pcbs"]=={"same":keys[:2]}


def test_missing_outline_remains_visible_after_layer_checks(tmp_path):
    queue = tmp_path/"queue.yaml"
    queue.write_text("",encoding="utf8")
    log = tmp_path/"builds.jsonl"
    receipts(log,dict(id="tree",status="assets_checked",cad="missing_outline",schematic="ok"))
    assert "missing_outline" in snapshot(tmp_path,queue)["errors"]["builds"]["tree"]
    receipts(log,dict(id="tree",status="assets_checked",cad="ready",schematic="ok"))
    assert not snapshot(tmp_path,queue)["errors"]["builds"]


def test_verified_pinout_review_expires_on_rebuild(tmp_path):
    queue = tmp_path / "queue.yaml"
    queue.write_text("", encoding="utf8")
    receipts(tmp_path/"source_intake.jsonl",dict(id="a",status="acquired",commit="abc"))
    log = tmp_path / "builds.jsonl"
    original = dict(id="a",status="reference_checked",report=dict(status="ready",pins=0))
    checked = dict(id="a",status="assets_checked",schematic="ok",time="2026-01-01T01:00:00+00:00")
    receipts(log,original,checked)
    reviews = tmp_path / "pinout_reviews.jsonl"
    review = dict(id="a",verified=True,commit="abc",time="2026-01-01T02:00:00+00:00",pins=28)
    receipts(reviews,dict(review,verified=False),dict(review,commit="old"))
    assert snapshot(tmp_path,queue)["empty_pinouts"]==["a"]
    receipts(reviews,review)
    assert snapshot(tmp_path,queue)["empty_pinouts"]==[]
    receipts(log,dict(id="a",status="building"),original,dict(checked,time="2026-01-01T03:00:00+00:00"))
    assert snapshot(tmp_path,queue)["empty_pinouts"]==["a"]


def test_empty_pinout_review_only_counts_current_completed_pass(tmp_path):
    queue = tmp_path / "queue.yaml"
    queue.write_text("", encoding="utf8")
    log = tmp_path / "builds.jsonl"
    for key, pins in (("shield",0),("sew",12),("legacy",None)):
        receipts(log, dict(id=key,status="reference_checked",report=dict(status="ready",pins=pins)),
                 dict(id=key,status="assets_checked",schematic="ok"))
    assert snapshot(tmp_path,queue)["empty_pinouts"] == ["shield"]
    receipts(log,dict(id="shield",status="building"))
    assert not snapshot(tmp_path,queue)["empty_pinouts"]
    receipts(log,dict(id="shield",status="reference_checked",report=dict(status="ready",pins=28)),
             dict(id="shield",status="assets_checked",schematic="ok"))
    assert not snapshot(tmp_path,queue)["empty_pinouts"]


def test_worker_never_sees_partial_packet(tmp_path, monkeypatch):
    from pathlib import Path
    packet = tmp_path / "result.yaml"
    write_yaml(packet, {"commit": "old"})
    original = packet.read_bytes()
    def interrupted(path, text, **kwargs):
        path.write_bytes(text[:2].encode())
        raise OSError("interrupted")
    monkeypatch.setattr(Path, "write_text", interrupted)
    with pytest.raises(OSError, match="interrupted"):
        write_yaml(packet, {"commit": "new"})
    assert packet.read_bytes() == original
    assert list(tmp_path.iterdir()) == [packet]


def test_live_read_and_retries(tmp_path, monkeypatch):
    monkeypatch.setattr(worker, "STATE", tmp_path)
    queue = tmp_path / "queue.yaml"
    queue.write_text('    status: "TODO"\n    status: "ADDED"\n')
    source = tmp_path / "source_intake.jsonl"
    receipts(source, dict(id="a",status="acquired",commit="1"),
             dict(id="a",status="existing"), dict(id="b",status="acquired",commit="2"))
    with source.open("a") as f:
        f.write('{"id":"c')
    assert dict(worker.candidates()) == {"a":"1", "b":"2"}
    log = tmp_path / "builds.jsonl"
    receipts(log, dict(id="a",status="reference_checked",report={"status":"ready"}),
             dict(id="a",status="layers_checked",layers=9),
             dict(id="a",status="error",error="test failure"))
    first = snapshot(tmp_path, queue)
    assert first["errors"]["builds"] == {"a":"test failure"}
    assert first["layer_images"] == 9 and first["waiting_for_build"] == 1
    assert first["repositories"] == {"TODO":1,"ADDED":1}
    receipts(log, dict(id="a",status="building"))
    retry = snapshot(tmp_path, queue)
    assert retry["layer_images"] == 0 and not retry["references"]
    assert not retry["errors"]["builds"]


def test_verified_product_review_supersedes_only_same_revision(tmp_path):
    queue = tmp_path / "queue.yaml"
    queue.write_text("")
    receipts(tmp_path/"source_intake.jsonl", *(dict(id=k,status="acquired",commit="new",
             product={"reason":"review vendor links"}) for k in ("a","b","c")))
    accepted = dict(verified=True,commit="new",product={"project_products":[{"product_id":"42"}]})
    receipts(tmp_path/"product_reviews.jsonl", dict(accepted,id="a"),
             dict(accepted,id="b",commit="old"),dict(accepted,id="c",verified=False))
    assert snapshot(tmp_path, queue)["products"] == {"reviewed and attached":1, "review vendor links":2}


def test_continue_after_bad_board(tmp_path, monkeypatch):
    monkeypatch.setattr(worker, "STATE", tmp_path)
    monkeypatch.setattr(sys, "argv", ["publish"])
    ids = ["oomp_project_github_a", "oomp_project_github_b"]
    receipts(tmp_path/"source_intake.jsonl", *(dict(id=k,status="acquired",commit="c") for k in ids))
    called = []
    def fake(key, commit, full):
        called.append(key)
        if key == ids[0]:
            raise ValueError("bad board")
    monkeypatch.setattr(worker,"build_one",fake)
    assert worker.main() == 1
    assert called == ids
    assert "bad board" in (tmp_path/"builds.jsonl").read_text()
    monkeypatch.setattr(sys, "argv", ["publish","--only","unknown"])
    with pytest.raises(SystemExit) as exc:
        worker.main()
    assert exc.value.code == 2


def test_resume_requires_receipt_revision_and_disk_check(tmp_path, monkeypatch):
    monkeypatch.setattr(worker, "STATE", tmp_path)
    monkeypatch.setattr(sys, "argv", ["publish", "--resume"])
    keys = ["oomp_project_github_" + x for x in ("ok","changed","missing","interrupted","failed")]
    for key in keys:
        receipts(tmp_path/"source_intake.jsonl", dict(id=key,status="acquired",commit="new"))
        receipts(tmp_path/"builds.jsonl",
                 dict(id=key,status="building",commit="old" if key==keys[1] else "new"),
                 dict(id=key,status="assets_checked",cad="ready"))
    receipts(tmp_path/"builds.jsonl",dict(id=keys[3],status="building",commit="new"),
             dict(id=keys[4],status="error",error="audit failed"))
    checked, built = [], []
    def recheck(key,commit):
        checked.append(key)
        if key==keys[2]:
            raise FileNotFoundError("missing file")
        return True
    monkeypatch.setattr(worker,"can_resume",recheck)
    monkeypatch.setattr(worker,"build_one",lambda key, *_: built.append(key))
    assert worker.main()==0
    assert checked==[keys[0],keys[2]]
    assert built==keys[1:]


def test_rebuild_first_revisits_only_the_named_receipt(tmp_path,monkeypatch):
    monkeypatch.setattr(worker,"STATE",tmp_path)
    keys=["oomp_project_github_"+x for x in "abc"]
    receipts(tmp_path/"source_intake.jsonl",*(dict(id=k,status="acquired",commit="rev") for k in keys))
    for k in keys[1:]:
        receipts(tmp_path/"builds.jsonl",dict(id=k,status="building",commit="rev"),
                 dict(id=k,status="assets_checked",cad="ready"))
    built,checked=[],[]
    monkeypatch.setattr(worker,"can_resume",lambda k,rev: checked.append(k) or True)
    monkeypatch.setattr(worker,"build_one",lambda k,*args: built.append(k))
    monkeypatch.setattr(sys,"argv",["publish","--resume","--rebuild-first",keys[2]])
    assert worker.main()==0
    assert built==[keys[2],keys[0]] and checked==[keys[1]]
    monkeypatch.setattr(sys,"argv",["publish","--resume","--rebuild-first","unknown"])
    with pytest.raises(SystemExit) as error:
        worker.main()
    assert error.value.code==2 and len(built)==2


def test_prioritize_one_board_without_repeating_or_dropping_others(tmp_path,monkeypatch):
    monkeypatch.setattr(worker,"STATE",tmp_path)
    keys=["oomp_project_github_"+x for x in "abc"]
    receipts(tmp_path/"source_intake.jsonl",*(dict(id=key,status="acquired",commit="rev") for key in keys))
    monkeypatch.setattr(sys,"argv",["publish","--first",keys[2]])
    built=[]
    monkeypatch.setattr(worker,"build_one",lambda key,*args:built.append(key))
    assert worker.main()==0
    assert built==[keys[2],keys[0],keys[1]]


def test_full_resume_rechecks_only_audited_full_packages(tmp_path,monkeypatch):
    from boards.ingestion.publish.resume import working as resume
    monkeypatch.setattr(worker, "STATE",tmp_path)
    monkeypatch.setattr(sys,"argv",["publish","--resume","--full"])
    keys = ["oomp_project_github_"+x for x in ("good","reference","broken","unchecked","old")]
    for i,key in enumerate(keys):
        receipts(tmp_path/"source_intake.jsonl",dict(id=key,status="acquired",commit="a"))
        receipts(tmp_path/"builds.jsonl",
                 dict(id=key,status="building",commit="a" if i!=4 else "b"),
                 dict(id=key,status="assets_checked",full_requested=i!=1,cad="ready",studio=True,
                      exports=True,checks={"violations":0} if i!=3 else None))
    built,checked=[],[]
    def full(board):
        checked.append(board.name)
        return board.name==keys[0]
    monkeypatch.setattr(worker,"can_resume",lambda *_:True)
    monkeypatch.setattr(resume,"full_current",full)
    monkeypatch.setattr(worker,"build_one",lambda key,c,full:built.append((key,full)))
    assert worker.main()==0
    assert built==[(key,True) for key in keys[1:]]
    assert checked==[keys[0],keys[2]]


def test_full_resume_checks_render_content_and_coverage(tmp_path):
    from boards.ingestion.publish.resume.working import REQUIRED,current_publication,checksum
    original=tmp_path/"original"
    original.mkdir()
    (original/"source_manifest.yaml").write_text("format: eagle\nfiles: [{path: x, sha256: abc}]")
    published={"conversion_inputs":dict(format="eagle",files={"x":"abc"})}
    for directory,required in REQUIRED.items():
        published[directory]={}
        for name in required:
            file=tmp_path/directory/name
            file.parent.mkdir(exist_ok=True,parents=True)
            file.write_bytes(b"fixture")
            published[directory][name]=checksum(file)
    coverage=tmp_path/"presentation/coverage.json"
    pcb=published["original_converted"]["working.kicad_pcb"]
    for digest in ("bad",pcb):
        coverage.write_text(json.dumps(dict(board_sha256=digest)))
        published["presentation"]["coverage.json"]=checksum(coverage)
        assert current_publication(tmp_path,published)==(digest==pcb)
    (tmp_path/"presentation/images/pcb_studio.png").write_bytes(b"changed")
    assert not current_publication(tmp_path,published)
