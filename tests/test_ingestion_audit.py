import pytest

from boards.ingestion.audit.working import component_counts, read_checks, schematic_status

DRC = """** Found 2 DRC violations **
    Local override; warning
    Rule; error
** Found 3 unconnected pads **
    Local override; error
** Found 4 Footprint errors **
** End of Report **
"""


def test_report_sections_keep_issues_separate():
    assert read_checks(DRC," ** ERC messages: 9  Errors 2  Warnings 7") == dict(
        violations=2, unconnected=3, footprint_errors=4, drc_errors=1, drc_warnings=1,
        erc_errors=2, erc_warnings=7)
    with pytest.raises(ValueError):
        read_checks(DRC.replace("End of Report",""))
    with pytest.raises(ValueError):
        read_checks(DRC," ** ERC messages: 10  Errors 2  Warnings 7")


def test_materials_count_uses_bom_rows(tmp_path):
    (tmp_path/"bom.csv").write_text("reference,status\nX1,unmatched\nJP1,matched\n")
    assert component_counts(tmp_path)==dict(physical_components=2, matched=1, unresolved=["X1"])


def test_legacy_schematic_preservation_is_reported_separately(tmp_path):
    files = ["working.kicad_pcb"]
    record = dict(source=dict(files=files))
    assert schematic_status(record,tmp_path) == "missing"
    files.append("legacy_kicad/original.sch")
    with pytest.raises(ValueError, match="no normalized schematic"):
        schematic_status(record,tmp_path)
    record["project_legacy_kicad_sources"] = ["original.sch"]
    assert schematic_status(record,tmp_path) == "legacy_unconverted"
    (tmp_path/"oomp").mkdir()
    (tmp_path/"oomp/working.kicad_sch").touch()
    assert schematic_status(record,tmp_path) == "present"


@pytest.mark.parametrize("file", ["working.sch","working.kicad_sch","legacy_kicad/new.kicad_sch"])
def test_legacy_warning_cannot_hide_a_missing_current_sheet(tmp_path,file):
    record = dict(project_legacy_kicad_sources=["old.sch"],
                  source=dict(files=["legacy_kicad/old.sch",file]))
    with pytest.raises(ValueError, match="no normalized schematic"):
        schematic_status(record,tmp_path)
