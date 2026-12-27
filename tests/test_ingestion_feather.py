import xml.etree.ElementTree as E

import pytest

from boards.ingestion.eagle.feather.working import trace,draft,positions


def example():
    pads = "".join(f'<pad name="{i}" x="{i}" y="0"/>' for i in range(1,29))
    links = "".join(f'<connect pin="D{i}" pad="{i}"/>' for i in range(1,29))
    board = E.fromstring(f'''<eagle><board>
      <libraries><library name="lib"><packages>
        <package name="FEATHERWING">{pads}
          <pad name="P$1" x="0" y="1"/><pad name="P$2" x="0" y="2"/>
        </package>
        <package name="hole"><pad name="P" x="0" y="1"/></package>
      </packages></library></libraries>
      <elements>
        <element name="MS1" package="FEATHERWING" library="lib" x="0" y="0" rot="MR90"/>
        <element name="JP1" package="hole" library="lib" x="1" y="4" rot="R90"/>
      </elements>
      <signals><signal name="GND"><contactref element="MS1" pad="4"/>
        <contactref element="MS1" pad="4"/><contactref element="JP1" pad="P"/>
      </signal></signals>
    </board></eagle>''')
    sheet = E.fromstring(f'''<eagle><schematic>
      <libraries><library name="lib"><devicesets><deviceset name="FEATHERWING">
        <devices><device name="" package="FEATHERWING"><connects>{links}</connects></device></devices>
      </deviceset></devicesets></library></libraries>
      <parts><part name="MS1" library="lib" deviceset="FEATHERWING" device=""/></parts>
      <sheets><sheet><nets><net name="GND"><segment><pinref part="MS1" pin="D4"/>
      </segment></net></nets></sheet></sheets>
    </schematic></eagle>''')
    return board,sheet


def test_header_trace_exposes_overlaps_and_unused_contacts():
    board,sheet = example()
    rows = trace(board,sheet,"MS1")
    assert len(rows) == 28
    assert rows[0]["pin"]=="D1" and rows[0]["net"] is None
    assert rows[3]["contacts"]==[("JP1","P")]
    assert rows[3]["xy"]==(0,4)
    assert rows[3]["coincident"]==[["JP1","P"]]
    with pytest.raises(ValueError,match="coincident"):
        draft(rows)


def test_pi_tft_hat_mr270_matches_wired_sda_endpoint():
    board,_ = example()
    element = board.find(".//element")
    element.attrib.update(x="56.515",y="65.024",rot="MR270")
    pad = board.find('.//pad[@name="3"]')
    pad.attrib.update(x="10.91",y="51.23")
    assert dict(positions(board,element))["3"] == (5.285,54.114)


def test_reserved_header_position_can_be_routed_on_a_specific_board():
    row = dict(pad="16",pin="NC",net="D4",contacts=[("U1","P4")],coincident=[])
    assert draft([row])["pins"]["16"]["name"]=="D4"
    assert draft([dict(row,net="GND")])["pins"]["16"]["name"]=="GND"
    assert draft([dict(row,net=None,contacts=[])])["pins"]["16"]["name"]=="NC"
    assert draft([dict(row,net="N$1")])["pins"]["16"]["name"]=="RESERVED"
    assert "U1.P4" in draft([dict(row,net="N$1")])["pins"]["16"]["description"]


@pytest.mark.parametrize("package,suffix",[("FEATHERWING_SMT2","'"),("FEATHERWING_SMT_NOHOLES","B"),
                                           ("FEATHERWING_SMT_NOHOLES","'")])
def test_surface_pairs_share_one_symbol_pin_but_have_separate_positions(package,suffix):
    board,sheet = example()
    pkg=board.find(".//package")
    for node in (pkg,board.find(".//element"),sheet.find(".//device")):
        node.set("name" if node is pkg else "package",package)
    for land in list(pkg):
        pkg.remove(land)
    for n,connection in enumerate(sheet.findall(".//connect"),1):
        connection.set("pad",f"{n} {n}{suffix}")
        for side,name in enumerate([str(n),f"{n}{suffix}"]):
            E.SubElement(pkg,"smd",name=name,x=str(n),y=str(side))
    other=E.SubElement(board.find(".//signal"),"contactref",element="MS1",pad="4"+suffix)
    rows=trace(board,sheet,"MS1")
    assert len(rows)==56 and [r['pad'] for r in rows[6:8]]==["4","4"+suffix]
    assert all(r["net"]=="GND" and r["pin"]=="D4" for r in rows[6:8])
    assert rows[6]["xy"]!=rows[7]["xy"]
    assert rows[6]["contacts"]==rows[7]["contacts"]==[("JP1","P")]
    board.find(".//signal").remove(other)
    with pytest.raises(ValueError,match="nets"):
        trace(board,sheet,"MS1")
    sheet.find(".//connect").set("pad","1 2'")
    with pytest.raises(ValueError,match="partner"):
        trace(board,sheet,"MS1")


@pytest.mark.parametrize("package",["MICROSHIELD","MICROSHIELD_DIM"])
def test_legacy_microshield_requires_matching_device_family_and_anchors(package):
    board,sheet=example()
    board.find(".//package").set("name",package)
    board.find(".//element").set("package",package)
    sheet.find(".//device").set("package",package)
    with pytest.raises(ValueError,match="library and device"):
        trace(board,sheet,"MS1")
    sheet.find(".//part").set("deviceset","MICROSHIELD")
    sheet.find(".//deviceset").set("name","MICROSHIELD")
    assert len(trace(board,sheet,"MS1"))==28
    board.find('.//pad[@name="P$2"]').set("name","29")
    with pytest.raises(ValueError,match="distinct"):
        trace(board,sheet,"MS1")


def test_check_mismatched_signals_and_device_variants():
    board,sheet = example()
    sheet.find(".//net").set("name","VS")
    with pytest.raises(ValueError,match="nets"):
        trace(board,sheet,"MS1")
    board,sheet = example()
    sheet.find(".//connect").set("pad","2")
    with pytest.raises(ValueError,match="distinct"):
        trace(board,sheet,"MS1")
    board,sheet = example()
    E.SubElement(E.SubElement(board.find(".//signals"),"signal",name="V"),"contactref",element="MS1",pad="4")
    with pytest.raises(ValueError,match="repeated"):
        trace(board,sheet,"MS1")
