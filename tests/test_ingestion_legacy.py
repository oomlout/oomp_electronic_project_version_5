from io import BytesIO
import pytest

from boards.definitions.download.legacy import working
from boards.definitions.working import read
from kicad_agents.project_import_helpers import (
    _candidate, _assign_board_names, append_project_record, build_project_record
)


def test_legacy_project_collects_evidence_without_inventing_a_hierarchy(tmp_path,monkeypatch):
    files = ["HW/Top.kicad_pcb","HW/Top.sch","HW/Child.sch","HW/Top.pro","HW/Top-cache.lib",
             "Other/Other.sch","HW/Logo.png"]
    item = _candidate(files[0],{p.lower():p for p in files})
    _assign_board_names([item])
    record = build_project_record(dict(full_name="demo/Widget"),[item])
    definition = read(append_project_record("demo",record,tmp_path))
    assert sorted(definition["project_legacy_kicad_sources"])==sorted(files[1:5])
    xml = b"EESchema Schematic File Version 2\r\n$Comp\r\n$EndComp\r\n"
    monkeypatch.setattr(working,"urlopen",lambda url,timeout: BytesIO(xml if url.endswith(".sch") else b"library"))
    rows,warnings=working.preserve(definition,"https://raw.githubusercontent.com/demo/Widget/main/",tmp_path)
    assert len(rows)==4 and warnings
    roles = {v["path"]:v["role"] for v in rows if v.get("role")}
    assert roles=={"legacy_kicad/Top.sch":"root","legacy_kicad/Child.sch":"supplemental"}
    assert (tmp_path/"legacy_kicad/Top.sch").read_bytes()==xml
    assert not (tmp_path/"working.sch").exists()
    assert "HW/Child.sch" not in working.inventory("HW/Top",files+["HW/Other.kicad_pcb"])


def test_legacy_source_must_be_eeschema(tmp_path,monkeypatch):
    monkeypatch.setattr(working,"urlopen",lambda *a,**k: BytesIO(b"<eagle/>"))
    record=dict(project_file_path="Board",project_legacy_kicad_sources=["Board.sch"])
    with pytest.raises(ValueError,match="Eeschema"):
        working.preserve(record,"https://raw.githubusercontent.com/demo/Widget/main/",tmp_path)
    assert not list(tmp_path.iterdir())


def test_compare_root_records_and_multiple_units():
    from boards.ingestion.legacy.working import compare, footprints
    from kicad_agents.sexpr import loads
    pcb, unlinked = footprints(loads('''(kicad_pcb
        (module "Mount" (fp_text reference REF**) (at 0 5))
        (module "Mount" (fp_text reference Ref**) (at 0 8))
        (module "Fiducial" (fp_text reference "") (at 10 5) (pad 1 smd circle))
        (module "lib:SO8" (fp_text reference U1) (fp_text value IC) (path /A1))
        (module "lib:SO8" (fp_text reference U2) (fp_text value IC) (path /B2)))'''))
    unit = '$Comp\nU 1 1 A1\nF 0 "U1"\nF 1 "IC"\nF 2 "lib:SO8"\n$EndComp\n'
    text = ("EESchema Schematic File Version 2\n"+unit+unit.replace("A1","C3")
            +unit.replace("U1","#PWR01")+unit.replace("U1","U9"))
    result = compare(text.replace("\n","\r\n"),pcb)
    assert len(unlinked) == 3 and unlinked[0]["at"] != unlinked[1]["at"]
    assert unlinked[2]["reference"] == "" and unlinked[2]["pads"][0]["kind"] == "smd"
    with pytest.raises(ValueError,match="Ambiguous"):
        footprints(loads('(kicad_pcb (module "IC" (fp_text reference "") (path /A1)))'))
    assert result["symbol_records"] == 4
    assert result["matching"] == 1 and result["non_power_units"] == 3
    assert result["repeated_references"] == ["U1"]
    assert result["pcb_only"] == ["U2"]
    assert [r["differences"] for r in result["records"]] == [[],["path"],["reference"]]
    with pytest.raises(ValueError,match="Incomplete"):
        compare(text+"$Comp\n",pcb)
    with pytest.raises(ValueError,match="Ambiguous"):
        footprints(loads('(kicad_pcb (module "test" (fp_text value IC)))'))
    with pytest.raises(ValueError,match="Eeschema"):
        compare("<eagle/>",pcb)


def test_symbol_cache_aliases_hidden_names_and_conflicts():
    from boards.ingestion.legacy.working import symbol_inventory
    sheet = "L +3.3V #PWR1\nL LOGO U1\nL NEW C1\nL +3.3V #PWR2\n"
    power = "DEF +3V3 #PWR\nALIAS +3.3V\nENDDEF\n"
    result = symbol_inventory(sheet,{"cache.lib":power+"DEF ~LOGO L\nENDDEF\n","rescue.lib":power})
    assert result["multiple"]==["+3.3V"]
    assert result["absent"]==["NEW"]
    assert result["found"]["LOGO"]==[dict(library="cache.lib",definition="~LOGO")]
    assert result["found"]["+3.3V"][0]["definition"]=="+3V3"
    assert symbol_inventory(sheet,{})["absent"]==["+3.3V","LOGO","NEW"]


def test_duplicate_pcb_references_retain_every_position_and_require_review():
    from boards.ingestion.legacy.working import compare, footprints
    from kicad_agents.sexpr import loads
    modules = [f'(module H (fp_text reference J2) (fp_text value JTAG) (path /FF) '
               f'(at 0 {y}) (pad 1 smd rect (net 2 GND)))' for y in range(4)]
    pcb, _ = footprints(loads("(kicad_pcb " + " ".join(modules) + ")"))
    rows = pcb["J2"]["placements"]
    assert [row["at"][-1] for row in rows] == ["0","1","2","3"]
    assert all(row["pads"][0]["net"][-1] == "GND" for row in rows)
    sheet = 'EESchema Schematic File Version 2\n$Comp\nU 1 1 FF\nF 0 "J2"\nF 1 "JTAG"\nF 2 "H"\n$EndComp\n'
    result = compare(sheet, pcb)
    assert result["matching"] == 0 and result["repeated_pcb_references"] == ["J2"]
    assert result["records"][0]["differences"] == ["multiple PCB placements"]
