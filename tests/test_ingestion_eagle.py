from io import BytesIO

import pytest
from boards.ingestion.eagle import working as eagle
from boards.definitions.download.working import fetch
from boards.definitions.working import read,save
from kicad_agents.project_import_helpers import (
    _assign_board_names, _candidate, append_project_record, build_project_record, load_decisions
)

PCB = b"""<eagle><drawing><board><elements><element name="R1" package="0603"/></elements>
<signals><signal name="GND"><contactref element="R1" pad="2"/></signal></signals>
</board></drawing></eagle>"""
SCH = b"""<eagle><drawing><schematic><libraries><library name="P"><devicesets>
<deviceset name="R"><devices><device name="" package="0603"><connects>
<connect gate="G" pin="B" pad="2"/></connects></device></devices></deviceset>
</devicesets></library></libraries><parts>
<part name="R1" library="P" deviceset="R" device=""/></parts><sheets><sheet><nets>
<net name="GND"><segment><pinref part="R1" gate="G" pin="B"/></segment></net>
</nets></sheet></sheets></schematic></drawing></eagle>"""


def test_pair_requires_same_signal_packages_and_pads():
    assert eagle.check_pair(PCB,SCH) == dict(packages=1,nets=1,contacts=1)
    for old,new in [(b"0603",b"1206"),(b'pad="2"',b'pad="1"'),(b"GND",b"VCC")]:
        with pytest.raises(ValueError):
            eagle.check_pair(PCB,SCH.replace(old,new))
    for bad in ("../test.sch","/test.sch","Hardware/test.brd","C:/other.sch"):
        with pytest.raises(ValueError):
            eagle.relative_schematic(bad)


def test_reviewed_artwork_and_optional_ground_shell_are_narrow_exceptions():
    pcb = PCB.replace(b"<elements>", b"""<libraries><library name="Art"><packages>
        <package name="LOGO"><rectangle/></package></packages></library></libraries>
        <elements><element name="A" package="LOGO" library="Art" value=""/>""").replace(
        b"</signal>", b'<contactref element="R1" pad="3"/></signal>')
    sch = SCH.replace(b"<devicesets>", b"""<symbols><symbol name="Shield">
        <pin name="GND@1" direction="pwr"/></symbol></symbols><devicesets>""").replace(
        b"<devices>", b'<gates><gate name="SHELL" symbol="Shield" addlevel="request"/></gates><devices>').replace(
        b"</connects>", b'<connect gate="SHELL" pin="GND@1" pad="3"/></connects>')
    assert eagle.check_pair(pcb,sch) == dict(packages=1,nets=1,contacts=1,artwork=["A"],shell=["R1.3"])
    for bad in (pcb.replace(b"<rectangle/>",b"<rectangle/><pad/>"),
                pcb.replace(b"<rectangle/>",b"<hole/>"),pcb.replace(b'pad="3"',b'pad="4"')):
        with pytest.raises(ValueError):
            eagle.check_pair(bad,sch)
    for bad in (sch.replace(b"request",b"always"),sch.replace(b"pwr",b"in"),
                sch.replace(b"<sheet>",b'<sheet><instances><instance part="R1" gate="SHELL"/></instances>')):
        with pytest.raises(ValueError):
            eagle.check_pair(pcb,bad)


def test_reviewed_schematic_reaches_source_manifest(tmp_path,monkeypatch):
    name = "Hardware/Board.brd"
    sch = "Hardware/Board-v13.sch"
    board = _candidate(name,{name.lower():name,sch.lower():sch})
    _assign_board_names([board])
    inspection = dict(repository="demo/Board",commit="f"*40,selected_boards=[board],eagle_schematics=[sch])
    decision = tmp_path/"decision.yaml"
    save(decision,dict(repository=inspection["repository"],overrides={name:dict(schematic_path=sch)}))
    def get(url,timeout):
        assert url.endswith((name,sch))
        return BytesIO(PCB if url.endswith(name) else SCH)
    monkeypatch.setattr(eagle,"urlopen",get)
    monkeypatch.setattr("boards.definitions.download.working.urlopen",get)
    with pytest.raises(ValueError):
        load_decisions(decision,dict(inspection,eagle_schematics=[]))
    selected,_ = load_decisions(decision,inspection)
    project = build_project_record(dict(full_name=inspection["repository"]),selected)
    path = append_project_record("demo",project,tmp_path/"config")
    assert read(path)["project_schematic_path"]==sch
    fetch(path)
    folder=path.parent/"original"
    assert (folder/"working.sch").read_bytes()==SCH
    assert read(folder/"source_manifest.yaml")["files"][1]["source_url"].endswith(sch)


def test_board_only_needs_review_and_isolated_vias(tmp_path,monkeypatch):
    import action_run_normalized_eagle as pipeline
    data = b"""<eagle><drawing><board><signals><signal name="N1">
        <via extent="1-16" x="0" y="1"/></signal></signals></board></drawing></eagle>"""
    for bad in (PCB,data.replace(b"<signals>",b"<pad/><signals>"),
                data.replace(b"</signal>",b"<wire/></signal>"),data.replace(b"1-16",b"1-2")):
        with pytest.raises(ValueError):
            eagle.via_array(bad)
    name = "Hardware/Proto.brd"
    board = _candidate(name,{name.lower():name})
    board["eagle_board_storage"]="xml"
    _assign_board_names([board])
    inspection = dict(repository="demo/Proto",commit="f"*40,selected_boards=[board],eagle_schematics=[])
    decision = tmp_path/"decision.yaml"
    save(decision,dict(repository=inspection["repository"],overrides={}))
    with pytest.raises(ValueError):
        load_decisions(decision,inspection)
    save(decision,dict(repository=inspection["repository"],overrides={name:dict(board_only=True)}))
    with pytest.raises(ValueError):
        load_decisions(decision,dict(inspection,eagle_schematics=["other.sch"]))
    monkeypatch.setattr(eagle,"urlopen",lambda *a,**kw: BytesIO(data))
    selected,_ = load_decisions(decision,inspection)
    project = build_project_record(dict(full_name=inspection["repository"]),selected)
    path = append_project_record("demo",project,tmp_path/"config")
    monkeypatch.setattr("boards.definitions.download.working.urlopen",lambda *a,**kw: BytesIO(data+b" "))
    with pytest.raises(ValueError,match="differs"):
        fetch(path)
    monkeypatch.setattr("boards.definitions.download.working.urlopen",lambda *a,**kw: BytesIO(data))
    fetch(path)
    folder = path.parent/"original"
    manifest = read(folder/"source_manifest.yaml")
    assert manifest["eagle_via_array"]==eagle.via_array(data)
    assert len(manifest["files"])==1 and manifest["warnings"]
    monkeypatch.setattr("boards.definitions.sources.working.materialize",lambda _:folder)
    assert pipeline.conversion_inputs(tmp_path)["eagle_via_array"]["vias"]==1
    manifest.pop("eagle_via_array")
    save(folder/"source_manifest.yaml",manifest)
    with pytest.raises(ValueError):
        pipeline.conversion_inputs(tmp_path)


def test_plated_field_checks_drills_and_coordinates(tmp_path):
    from hashlib import sha256
    from boards.presentation.prototyping.working import geometry
    from boards.presentation.publication.working import add_links
    raw = b"""<eagle><drawing><board><signals>
        <signal><via x="2" y="0" drill="1"/></signal>
        <signal><via x="2" y="2.54" drill="1"/></signal>
        </signals></board></drawing></eagle>"""
    folder = tmp_path/"original"
    folder.mkdir()
    (folder/"working.brd").write_bytes(raw)
    review = dict(vias=2,sha256=sha256(raw).hexdigest())
    pcb = b"(kicad_pcb (via (at 4 5.54) (drill 1)) (via (at 4 3) (drill 1)))"
    def read_points(data):
        (tmp_path/"working.kicad_pcb").write_bytes(data)
        return geometry(tmp_path,dict(origin=[2,2],pcb="working.kicad_pcb",
                                      pcb_sha256=sha256(data).hexdigest()),review)
    assert read_points(pcb)==[(2,1,1),(2,3.54,1)]
    for bad in (pcb.replace(b"5.54",b"5.44"),pcb.replace(b"drill 1",b"drill 2")):
        with pytest.raises(ValueError,match="positions or drills"):
            read_points(bad)
    page=add_links("# Proto",["images/pinout.pdf","bom.csv","pinout.csv"],review)
    assert "Via map" in page and "2 isolated plated holes" in page and ".csv" not in page
    assert "No schematic was supplied" in page
    review["empty_schematic"] = True
    sheet = folder/"working.sch"
    sheet.write_text("<eagle><drawing><schematic/></drawing></eagle>")
    assert len(read_points(pcb)) == 2
    assert "no parts or nets" in add_links("# Proto",["images/pinout.pdf"],review)
    sheet.write_text("<eagle><drawing><schematic><parts><part/></parts></schematic></drawing></eagle>")
    with pytest.raises(ValueError, match="without components"):
        read_points(pcb)
