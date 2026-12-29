"""Offline proposed source intake checks."""
import hashlib
import json
from unittest.mock import patch

import pytest

from boards.ingestion.proposals.working import stage, source_map
from boards.ingestion.proposals.shortlist import identity, SKIP, make_row


def pair(tmp_path, sheet=b"(kicad_sch)"):
    root = tmp_path/"cache"
    (root/"pcb").mkdir(parents=True)
    row = dict(repository="ExampleVendor/Sensor", project="Test sensor", revision_sha="a"*40)
    for kind, ext, raw in (("pcb","pcb",b"(kicad_pcb)"),("schematic","sch",sheet)):
        name = "pcb/Test.kicad_"+ext
        (root/name).write_bytes(raw)
        row[kind+"_path"] = name
        row[kind+"_sha256"] = hashlib.sha256(raw).hexdigest()
    return row,root,tmp_path/"stage"


def test_resume_and_local_edits(tmp_path):
    row,cache,base = pair(tmp_path)
    status,key = stage(row,cache,base)
    assert status == "staged"
    with patch("boards.ingestion.proposals.working.urlopen",side_effect=AssertionError):
        assert stage(row,base=base) == ("verified",key)
        with pytest.raises(ValueError):
            stage(dict(row,notices=["LICENSE"]),base=base)
        with pytest.raises(ValueError):
            stage(dict(row,schematic_sha256=row["pcb_sha256"]),base=base)
        saved = base/"parts"/key/"oomp_normalized/original/working.kicad_pcb"
        saved.write_bytes(b"local changes")
        with pytest.raises(RuntimeError):
            stage(row,base=base)
        assert saved.read_bytes() == b"local changes"


def test_nested_and_missing(tmp_path):
    row,cache,base = pair(tmp_path,b'(kicad_sch (sheet (property "Sheetfile" "child.kicad_sch")))')
    with pytest.raises(Exception,match="Missing hierarchical sheet"):
        stage(row,cache,base)
    assert not (base/"config").exists()
    (cache/"pcb/child.kicad_sch").write_bytes(b"(kicad_sch)")
    row["extra_sheets"] = ["pcb/child.kicad_sch"]
    assert stage(row,cache,base)[0] == "staged"


def test_rejected_inputs(tmp_path):
    row,cache,base = pair(tmp_path)
    with pytest.raises(ValueError,match="Changed source"):
        stage(dict(row,pcb_sha256="0"*64),cache,base)
    for update in [dict(hold="manual"),dict(revision_sha="main"),dict(notices=["../LICENSE"]),
                   dict(extra_sheets=["pcb/working.kicad_sch"]),dict(project_path="pcb/other.kicad_pro")]:
        with pytest.raises(ValueError):
            stage(dict(row,**update),cache,base)
    assert not (base/"config").exists()


def test_inventory():
    assert identity("A/B","design.v1.kicad_pro")==identity("a/b","design.v1.kicad_pcb")
    assert SKIP.search("A/B/PANEL/board.brd") and SKIP.search("a/app/proguard-rules.pro")
    row = make_row("A/B","one & two.brd","a"*40)
    assert row["source"].endswith("/one%20%26%20two.brd") and not row["schematic"]

