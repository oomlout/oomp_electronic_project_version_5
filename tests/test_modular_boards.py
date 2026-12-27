from hashlib import sha256
import json
from pathlib import Path

import pymupdf
import pytest
import yaml

from boards.cad.record.working import refresh
from boards.definitions.working import create, identifier, read, read_group, update_inputs
from boards.definitions.sources.working import materialize, checked
from boards.presentation.working import generate


PCB = b"""(kicad_pcb
 (version 20240108)
 (general (thickness 1.6))
 (gr_rect (start 5 10) (end 35 32) (layer "Edge.Cuts"))
 (gr_circle (center 25 26) (end 70 90) (layer "F.SilkS"))
 (footprint "Connector:PinHeader" (layer "F.Cu") (at 10 15 90)
   (property "Reference" "J1") (property "Value" "CONN")
   (pad "1" thru_hole circle (at 0 0) (size 2 2) (drill 1) (layers "*.Cu" "*.Mask") (net 1 "GND"))
   (pad "2" thru_hole circle (at 2 0) (size 2 2) (drill 1) (layers "*.Cu" "*.Mask") (net 2 "SCL")))
)
"""


@pytest.fixture
def example(tmp_path):
    data = dict(taxonomy_1="oomp", taxonomy_2="project", taxonomy_3="github", taxonomy_4="example",
                taxonomy_5="demo", taxonomy_6="current", project_github_repository="Demo",
                project_github_url="https://github.com/example/Demo", project_git_ref="main",
                project_git_url="https://github.com/example/Demo.git", project_version="current",
                project_file_path="design/Board",project_file_basename="Board",
                source={"files":["working.kicad_pcb"]})
    path = create(tmp_path / "config", data)
    path.write_bytes(b"# keep this comment\n" + path.read_bytes())
    (path.parent / "original").mkdir()
    (path.parent / "original/working.kicad_pcb").write_bytes(PCB)
    board = tmp_path / "parts" / identifier(data)
    materialize(board)
    return board, path


def test_native_definition_round_trip(example):
    board, path = example
    assert read_group(path)["projects"][0]["versions"][0]["_definition"] == read(path)
    original = path.read_bytes()
    record = refresh(board)
    assert path.read_bytes().startswith(original)
    assert yaml.safe_load(path.read_bytes()) == record
    assert "cad" not in read(path)
    cad = record["cad"]
    assert (cad["width"],cad["height"],cad["thickness"]) == (30,22,1.6)
    assert [(p["x"],p["y"]) for p in cad["pins"]] == [(5,5),(5,3)]
    assert cad["pins"][0]["description"] == "Ground reference"
    assert cad["pins"][1]["name"] == "SCL"
    update_inputs(path, {"connector_overrides":{"J1":{"pins":{"2":{"description":"Clock output"}}}}})
    assert refresh(board)["cad"]["pins"][1]["description"] == "Clock output"
    assert path.read_bytes().startswith(b"# keep this comment")
    with pytest.raises(FileExistsError):
        create(board.parents[1] / "config", read(path))


def test_generated_publication_preserves_notes_and_detects_edits(example):
    board, path = example
    (board / "README.md").write_text("# Test\n\nReviewed details.\n",encoding="utf-8")
    assert generate(board) == "ready"
    norm = board / "oomp_normalized"
    output = norm / "presentation"
    files = json.loads((norm/"generated_reference.json").read_bytes())["files"]
    for relative, digest in files.items():
        assert sha256((output/relative).read_bytes()).hexdigest() == digest
    with pymupdf.open(output/"contact_sheet.pdf") as document:
        assert len(document) == 3
        assert "J1.1" in document[2].get_text()
    assert generate(board) == "current"
    assert "Reviewed details." in (board / "README.md").read_text(encoding="utf-8")
    (output/"pinout.csv").unlink()
    assert generate(board) == "ready"
    (output/"pinout.csv").write_bytes(b"edited")
    with pytest.raises(RuntimeError, match="Edited reference"):
        generate(board,force=True)


def test_source_edit_protection_and_path_validation(example):
    board,path = example
    for invalid in ("../x","/outside",""):
        with pytest.raises(ValueError):
            checked(path.parent,invalid)
    original = board / "oomp_normalized/original/working.kicad_pcb"
    (path.parent / "original/working.kicad_pcb").write_bytes(PCB + b"\n")
    materialize(board)
    assert original.read_bytes() == PCB + b"\n"
    original.write_bytes(b"local edits")
    with pytest.raises(RuntimeError, match="Local original"):
        materialize(board)


def test_circle_and_missing_outline(example):
    board, path = example
    pcb = board / "oomp_normalized/original/working.kicad_pcb"
    pcb.write_bytes(b'(kicad_pcb (gr_circle (center 5 5) (end 11 5) (layer "Edge.Cuts")))')
    assert refresh(board)["cad"]["width"] == pytest.approx(12)
    pcb.write_bytes(b"(kicad_pcb)")
    assert refresh(board)["cad"]["status"] == "missing_outline"
    pcb.unlink()
    assert refresh(board)["cad"]["status"] == "missing_cad"


def test_stale_matches_never_promote_candidates(example):
    board,path = example
    matches = board / "oomp_normalized/oomp/matches.json"
    matches.parent.mkdir()
    data = {"pcb_sha256":"wrong","references":{"J1":{"accepted":True,"oomp_id":"header"}}}
    matches.write_text(json.dumps(data))
    cad = refresh(board)["cad"]
    assert cad["match_source"] == "stale" and not cad["components"][0]["oomp_id"]
    data["pcb_sha256"] = sha256(PCB).hexdigest()
    matches.write_text(json.dumps(data))
    assert refresh(board)["cad"]["components"][0]["oomp_id"] == "header"


def test_local_build_uses_only_one_record_and_never_checkpoints(example,monkeypatch):
    from boards.build.working import build
    import action_run_normalized_eagle as runner
    board, path = example
    calls = []
    def record_stage(target, stage, *, force=False):
        assert target == board
        calls.append(stage)
    monkeypatch.setattr(runner,"run_action",record_stage)
    assert build(board.parents[1],board.name) == "ready"
    assert calls == ["convert","match","readme"]
    assert (board/"working.yaml").is_file()
    assert (board.parents[1]/"parts_source"/board.name/"working.yaml").is_file()
    assert build(board.parents[1],board.name,assets_only=True) == "current"
    assert len(calls) == 3
    with pytest.raises(ValueError):
        build(board.parents[1],"../invalid")


def test_linked_sheet_download_stays_inside_source_tree(tmp_path,monkeypatch):
    from boards.definitions.download import working
    from io import BytesIO
    urls = []
    def fetch(url, timeout):
        urls.append(url)
        return BytesIO(b"(kicad_sch (version 20240108))")
    monkeypatch.setattr(working,"urlopen",fetch)
    source = tmp_path/"working.kicad_sch"
    url = "https://raw.githubusercontent.com/vendor/board/main/Hardware/Root.kicad_sch"
    source.write_text('(kicad_sch (sheet (property "Sheetfile" "Power rails/main.kicad_sch")))')
    assert working.linked_sheets(tmp_path,url)[0]["path"] == "Power rails/main.kicad_sch"
    assert urls == [url.replace("Root.kicad_sch","Power%20rails/main.kicad_sch")]
    assert working.linked_sheets(tmp_path,url) == []
    source.write_text('(kicad_sch (sheet (property "Sheetfile" "../unrelated.kicad_sch")))')
    with pytest.raises(ValueError,match="External or invalid"):
        working.linked_sheets(tmp_path,url)
    assert len(urls) == 1


def test_audit_counts_real_pages_and_rejects_corrupt_asset(example):
    from boards.verification.working import inspect
    from boards.definitions.working import save
    board,path = example
    save(path.parent/"original/source_manifest.yaml",dict(files=[
        dict(path="working.kicad_pcb",sha256=sha256(PCB).hexdigest())]))
    generate(board)
    assert inspect(path)["sheets"] == 3
    (board/"oomp_normalized/presentation/board_reference.pdf").write_bytes(b"corrupt")
    assert inspect(path)["status"] == "error"


def test_survey_includes_pinout_after_long_drill_schedule(tmp_path):
    from boards.presentation.reference.working import survey
    from PIL import Image
    with pymupdf.open() as doc:
        for color in [(1,1,1),(1,0,0),(1,0,0),(0,0,1)]:
            page = doc.new_page(width=842,height=595)
            page.draw_rect(page.rect, color=color, fill=color)
        survey(doc, tmp_path, tmp_path, 18)
    with Image.open(tmp_path/"survey.png") as image:
        assert image.getpixel((110,480)) == (0,0,255)
