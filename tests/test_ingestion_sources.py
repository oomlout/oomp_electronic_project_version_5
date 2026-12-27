import pytest

from boards.definitions.working import read,save
from boards.ingestion.sources import working as worker


@pytest.mark.parametrize("design,companion,kind", [
    ("Board.BRD","board.SCH","eagle"), ("Board.KICAD_PCB","BOARD.kicad_dru","kicad"),
])
def test_inspected_case_survives_acquisition(tmp_path,monkeypatch,design,companion,kind):
    from io import BytesIO
    from kicad_agents.project_import_helpers import _candidate,_assign_board_names,build_project_record,append_project_record
    config = tmp_path/"config"
    monkeypatch.setattr(worker,"CONFIG",config/"part_details")
    monkeypatch.setattr(worker,"STATE",tmp_path)
    paths = {p.lower():p for p in (design,companion)}
    item = _candidate(design, paths)
    _assign_board_names([item])
    project = build_project_record(dict(full_name="demo/Widget"),[item])
    path = append_project_record("demo",project,config)
    packet = tmp_path/"result.yaml"
    result = dict(repository="demo/Widget",definition_file=str(path),commit="d"*40)
    save(tmp_path/"inspection.yaml",dict(result,source_documents=[]))
    candidate = dict(path=design,format=kind,board=item["board"])
    assert worker.find_definition(result,candidate) == path
    urls = []
    def get(url,timeout):
        urls.append(url.rsplit("/",1)[-1])
        return BytesIO(b"<eagle/>" if kind=="eagle" else b"(version 1)" if url.endswith("_dru") else b"(kicad_pcb)")
    monkeypatch.setattr("boards.definitions.download.working.urlopen",get)
    assert worker.acquire(path,packet,result)==("acquired",2,[])
    assert urls == [design,companion]
    assert read(path)["source"]["files"] == ["working"+ext for ext in item["project_file_extensions"]]


def test_source_spelling_cannot_redirect_download(tmp_path,monkeypatch):
    from boards.definitions.download.working import fetch
    path,_,_ = definition(tmp_path,monkeypatch)
    save(path,dict(read(path),project_source_paths={".brd":"Hardware/other.brd"}))
    with pytest.raises(ValueError,match="only change case"):
        fetch(path)


def definition(tmp_path,monkeypatch,slug="light"):
    config = tmp_path/"config"
    monkeypatch.setattr(worker,"CONFIG",config)
    monkeypatch.setattr(worker,"STATE",tmp_path)
    path=config/("oomp_project_github_demo_lamp_"+slug+"_current")/"working.yaml"
    data={f"taxonomy_{i}":v for i,v in enumerate(path.parent.name.split("_"),1)}
    data.update(project_board=slug,project_git_ref="main",project_file_path="Hardware/"+slug,
        project_github_url="https://github.com/demo/lamp",project_git_url="https://github.com/demo/lamp.git",
        project_version="current",project_source_format="eagle")
    save(path,data)
    result=dict(repository="demo/lamp",commit="f"*40,definition_file=str(path))
    save(tmp_path/"inspection.yaml",dict(result,source_documents=["README.md","license.txt"]))
    return path, result, dict(board=slug,path="Hardware/"+slug+".brd",format="eagle")


def test_packet_siblings_and_evidence(tmp_path,monkeypatch):
    path,result,item = definition(tmp_path,monkeypatch)
    other,_,sibling = definition(tmp_path,monkeypatch,"dark")
    assert worker.find_definition(result,item)==path
    assert worker.find_definition(result,sibling)==other


def test_adopt_manual_sources_keeps_cad_and_rejects_drift(tmp_path,monkeypatch):
    from io import BytesIO
    path,result,item = definition(tmp_path,monkeypatch)
    packet = tmp_path/"result.yaml"
    def download(url,timeout):
        return BytesIO(b"<eagle>board</eagle>")
    monkeypatch.setattr(worker,"urlopen",download)
    monkeypatch.setattr("boards.definitions.download.working.urlopen",download)
    worker.acquire(path,packet,result)
    original=path.parent/"original"
    manifest=original/"source_manifest.yaml"
    info=read(manifest)
    info.pop("upstream_commit")
    info["files"]=[e for e in info["files"] if e["path"].startswith("working.")]
    for name in ("README.upstream.md","license.txt"):
        (original/name).unlink()
    save(manifest,info)
    record=read(path)
    record["source"]["files"]=["working.brd","working.sch"]
    save(path,record)
    before=(original/"working.brd").stat().st_mtime_ns
    monkeypatch.setattr("boards.definitions.download.working.urlopen",lambda *a,**k: BytesIO(b"<eagle>other</eagle>"))
    with pytest.raises(ValueError,match="differ"):
        worker.adopt(path,packet,result)
    assert "upstream_commit" not in read(manifest)
    monkeypatch.setattr("boards.definitions.download.working.urlopen",download)
    assert worker.adopt(path,packet,result)==("acquired",4,[])
    assert read(manifest)["upstream_commit"]==result["commit"]
    assert "license.txt" in read(path)["source"]["files"]
    assert (original/"working.brd").stat().st_mtime_ns==before


def test_reject_unknown_identity(tmp_path,monkeypatch):
    path,result,item = definition(tmp_path,monkeypatch)
    _,_,sibling = definition(tmp_path,monkeypatch,"dark")
    with pytest.raises(ValueError):
        worker.find_definition(result,dict(sibling,path="Hardware/light.brd"))
    with pytest.raises(ValueError):
        worker.find_definition(dict(result,commit="main"),item)


def test_acquire_pins_and_protects(tmp_path,monkeypatch):
    from io import BytesIO
    path,result,item=definition(tmp_path,monkeypatch)
    packet=tmp_path/"result.yaml"
    urls=[]
    def download(url,timeout):
        urls.append(url)
        return BytesIO(b"<eagle>example</eagle>")
    monkeypatch.setattr(worker,"urlopen",download)
    monkeypatch.setattr("boards.definitions.download.working.urlopen",download)
    assert worker.acquire(path,packet,result)==("acquired",4,[])
    assert len(urls)==4 and all(result["commit"] in url for url in urls)
    assert read(path)["project_git_ref"]=="main"
    original=path.parent/"original"
    assert read(original/"source_manifest.yaml")["upstream_commit"]==result["commit"]
    assert worker.acquire(path,packet,result)[0]=="existing" and len(urls)==4
    (original/"working.sch").write_bytes(b"local edits")
    with pytest.raises(ValueError,match="hash mismatch"):
        worker.acquire(path,packet,result)
    assert (original/"working.sch").read_bytes()==b"local edits"


def test_failed_fetch_is_unpublished(tmp_path,monkeypatch):
    path,result,_=definition(tmp_path,monkeypatch)
    before=path.read_bytes()
    def fail(*args,**kw):
        raise TimeoutError()
    monkeypatch.setattr("boards.definitions.download.working.urlopen",fail)
    with pytest.raises(TimeoutError):
        worker.acquire(path,tmp_path/"result.yaml",result)
    assert path.read_bytes()==before
    assert not (path.parent/"original").exists()
