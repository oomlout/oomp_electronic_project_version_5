from xml.etree import ElementTree as ET
import pytest

from boards.ingestion.eagle.contacts.working import Contacts, verify_guide


def pair():
    refs = ["A", "C", "B"]
    parts = "".join(f'<part name="{r}" library="L" deviceset="D" device=""/>' for r in refs)
    elements = "".join(f'<element name="{r}" library="L" package="P" x="{i}" y="0"/>'
                       for i, r in enumerate(refs))
    signals = nets = ""
    for i, contacts in enumerate([[("A", "1")], [("A","2"), ("C","1")], [("C","2"), ("B","1")]]):
        pads = "".join(f'<contactref element="{r}" pad="{n}"/>' for r,n in contacts)
        pins = "".join(f'<pinref part="{r}" gate="G" pin="D{n}"/>' for r,n in contacts)
        signals += f'<signal name="N{i}">{pads}</signal>'
        nets += f'<net name="N{i}"><segment>{pins}</segment></net>'
    board = ET.fromstring(f'''<eagle><board><libraries><library name="L"><packages>
      <package name="P"><smd name="1" x="1" y="0"/><smd name="2" x="2" y="0"/>
      <pad name="P$1" x="3" y="0"/></package></packages></library></libraries>
      <elements>{elements}</elements><signals>{signals}</signals></board></eagle>''')
    sheet = ET.fromstring(f'''<eagle><schematic><libraries><library name="L"><devicesets>
      <deviceset name="D"><devices><device name="" package="P"><connects>
      <connect gate="G" pin="D1" pad="1"/><connect gate="G" pin="D2" pad="2"/>
      </connects></device></devices></deviceset></devicesets></library></libraries>
      <parts>{parts}</parts><sheets><sheet><nets>{nets}</nets></sheet></sheets>
      </schematic></eagle>''')
    return board, sheet


def test_unmapped_pad_and_repeated_contact():
    b, s = pair()
    ET.SubElement(b.findall(".//signal")[1], "contactref", element="C", pad="1")
    rows = Contacts(b,s).rows("A")
    assert rows[1]["contacts"] == [("C","1")]
    assert rows[2]["pad"] == "P$1" and not rows[2]["mapped"]
    assert rows[2]["net"] is None and not rows[2]["contacts"]


def test_follows_connections_instead_of_reference_order():
    rows = Contacts(*pair()).chain("A","D1","D2","B","1")
    assert [row["reference"] for row in rows] == ["A","C"]
    assert rows[-1]["output_net"] == "N2"


def test_conflicting_board_assignment():
    b, s = pair()
    ET.SubElement(b.find(".//signal"), "contactref", element="C", pad="1")
    with pytest.raises(ValueError, match="Conflicting PCB"):
        Contacts(b,s)


def test_disagrees_with_schematic():
    b, s = pair()
    s.find(".//net").set("name", "different")
    with pytest.raises(ValueError, match="A.1 has PCB"):
        Contacts(b,s).rows("A")


def test_branch_rejected():
    b, s = pair()
    ET.SubElement(b.findall(".//signal")[1], "contactref", element="J1", pad="2")
    with pytest.raises(ValueError, match="destination"):
        Contacts(b,s).chain("A","D1","D2","B","1")


def test_loop_rejected():
    b, s = pair()
    ET.SubElement(b.find(".//signal"), "contactref", element="B", pad="2")
    ET.SubElement(s.find(".//segment"), "pinref", part="B", pin="D2", gate="G")
    with pytest.raises(ValueError, match="Loop"):
        Contacts(b,s).chain("A","D1","D2","J1","1")


def guide_example():
    b, s = pair()
    b.find(".//element").set("rot","MR0")
    for pad in b.findall(".//smd"):
        pad.set("layer","16")
    b.find(".//signal").set("name","!EN")
    s.find(".//net").set("name","!EN")
    refs = {"A": Contacts(b,s).rows("A")}
    guide = [dict(reference="A",pin="1",x="9",y="1",net="~{EN}",side="front"),
             dict(reference="A",pin="2",x="8",y="1",net="N1",side="front")]
    return b, refs, guide


def test_mirrored_surface_and_active_low_alias():
    report = verify_guide(*guide_example())
    assert report == dict(contacts=2,surface_lands=2,unmapped=[["A","P$1"]],offset_spread_mm=[0,0])


def test_hyphenated_active_low_label_retains_voltage_and_polarity():
    b, refs, guide = guide_example()
    refs["A"][0]["net"] = "!ON-5V"
    guide[0]["net"] = "~{ON-5V}"
    assert verify_guide(b, refs, guide)["contacts"] == 2
    for different in ("ON-5V", "~{ON}-5V", "~{ON-3V}"):
        guide[0]["net"] = different
        with pytest.raises(ValueError, match="net"):
            verify_guide(b, refs, guide)


@pytest.mark.parametrize("change", [
    {"net":"EN"}, {"side":"back"}, {"pin":"3"}, {"x":"nan"}, {"y":1.1}])
def test_rejects_changed_guide(change):
    b, refs, guide = guide_example()
    guide[0].update(change)
    with pytest.raises(ValueError):
        verify_guide(b,refs,guide)


def test_rejects_repeated_or_extra_contact():
    b, refs, guide = guide_example()
    for number in ("1", "P$1"):
        with pytest.raises(ValueError):
            verify_guide(b, refs, guide+[dict(guide[0],pin=number)])


def test_all_pads_also_verifies_unmapped_unconnected_lands():
    b, refs, guide = guide_example()
    with pytest.raises(ValueError,match="P"):
        verify_guide(b,refs,guide,all_pads=True)
    guide.append(dict(reference="A",pin="P$1",x="7",y="1",net="",side="back"))
    report = verify_guide(b,refs,guide,all_pads=True)
    assert report["contacts"]==3 and report["unmapped"]==[["A","P$1"]]
    guide[-1]["net"]="GND"
    with pytest.raises(ValueError,match="net"):
        verify_guide(b,refs,guide,all_pads=True)


def test_embedded_active_low_label_preserves_both_neighbors():
    b, refs, guide = guide_example()
    refs["A"][0]["net"]="AUX1/DFU_!ACTIVE!/USR_BTN"
    guide[0]["net"]="AUX1/DFU_~{ACTIVE}/USR_BTN"
    assert verify_guide(b,refs,guide)["contacts"]==2
    guide[0]["net"]="AUX1/DFU_~{ACTIVE}"
    with pytest.raises(ValueError,match="net"):
        verify_guide(b,refs,guide)
