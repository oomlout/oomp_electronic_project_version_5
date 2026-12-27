import pytest
from mcp_server.schematic.working import cli, portable, load
from mcp_server.schematic.compare.working import compare_net
from mcp_server.schematic.query.working import overview, symbols, circuit
from mcp_server.schematic.images.working import view
from mcp_server.storage.working import board_dir, encode

AD = "oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current"
HAT = "oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current"


def test_real_sheet_and_neighbours():
    b = board_dir(AD)
    report,_ = load(b)
    result = symbols(report,"U1","",0,"8",0,25)
    assert result["component"]["value"]=="ADXL343"
    assert result["items"][0]["net"]=="INT1"
    assert circuit(report,"U1","8",0,5)["items"][0]["peers"][0]["reference"]=="JP1"
    assert any(p["other_net"]=="GND" for p in circuit(report,"U1","1",0,5)["items"][0]["peers"])
    for bad in ([0,0,0,2],[1,2],[999,999,10,10],[0,1,5,float("inf")]):
        with pytest.raises(ValueError):
            view(b,region_mm=bad)


def test_multisheet():
    b = board_dir(HAT)
    report,_ = load(b)
    data = overview(report,"",2,0,10)
    assert len(data["sheets"])==3
    assert "TFT" in data["sheets"][1]["name"]
    assert data["items"]
    assert view(b,2)[0].startswith(b"\x89PNG")
    with pytest.raises(ValueError):
        overview(report,"",4,0,10)


def test_changed_child_and_untrusted_paths(tmp_path):
    root = tmp_path/"original_converted"
    root.mkdir()
    (root/cli.ROOT_SHEET).write_bytes(b'root')
    sheet = root/"child.kicad_sch"
    sheet.write_bytes(b'child')
    key = cli.fingerprint(*cli.inputs(tmp_path))
    sheet.write_bytes(b'changed')
    assert key!=cli.fingerprint(*cli.inputs(tmp_path))
    with pytest.raises(ValueError):
        cli.validate({cli.ROOT_SHEET:b'(sheet (property "Sheetfile" "../secret.kicad_sch"))'})
    pro = {"schematic":{"top_level_sheets":[{"filename":"old.kicad_sch","uuid":"abc"}]}}
    files = {"working.kicad_pro":encode(pro),cli.ROOT_SHEET:b"other"}
    with pytest.raises(ValueError):
        cli.validate(portable(files))
    files[cli.ROOT_SHEET]=b'(path "/abc")'
    cli.validate(portable(files))
    assert files["working.kicad_pro"]==encode(pro)


def test_name_independent_comparison():
    a,b,c = ("U1","1"),("C1","1"),("U1","2")
    expected = {a,b}
    def check(groups):
        reverse = {p:{name for name,pins in groups.items() if p in pins} for p in expected}
        return compare_net("X",expected,groups,reverse)["status"]
    assert check({"X":expected})=="same"
    assert check({"Y":expected})=="renamed"
    assert check({"X":{a},"Y":{b}})=="multiple_pcb_nets"
    assert check({"X":{a,b,c}})=="extra_pads"
    assert check({"X":{a}})=="missing_pads"
    assert check({"":{a,b}})=="unassigned"


def test_missing_and_isolated():
    from mcp_server.functions.get_schematic.working import working
    assert working("oomp_project_github_adafruit_adafruit_learning_system_guides_525floppy_current")["available"] is False
    r = working("oomp_project_github_adafruit_kicad_libraries_minimal_p4_current")
    assert r["scope"]=="isolated_sheet" and r["warnings"]


def test_rebound_root_without_instance_uuid():
    _, files = cli.inputs(board_dir("oomp_project_github_sparkfun_spark_fun_qwiic_imu_bmi330_spark_fun_qwiic_imu_bmi330_current"))
    with pytest.raises(ValueError):
        cli.validate(files)
    cli.validate(portable(files))
