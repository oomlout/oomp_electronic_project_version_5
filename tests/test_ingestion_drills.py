import xml.etree.ElementTree as ET

import pytest

from boards.ingestion.eagle.drills.working import compare


def board():
    return ET.fromstring("""<eagle><board>
      <plain><hole x="4" y="5" drill="1"/><hole x="4" y="5" drill="1"/></plain>
      <libraries><library name="lib"><packages><package name="mount">
        <hole x="1" y="2" drill="3.302"/><pad name="P" x="2" y="0" drill="1"/>
      </package></packages></library></libraries>
      <elements>
        <element name="H1" package="mount" library="lib" x="12" y="6" rot="MR270"/>
      </elements>
      <signals><signal name="GND"><via x="4" y="5" drill="1"/></signal></signals>
    </board></eagle>""")


def drill(x, diameter, plating="unplated"):
    return dict(x=x, y=3, drill_x=diameter, drill_y=diameter, plating=plating)


def test_transformed_footprint_and_duplicate_holes():
    cad = dict(holes=[drill(2,1), drill(2,1), drill(2,1,"plated")],
               off_board_holes=[drill(8.001,3.302)])
    assert compare(board(),cad,2,8) == dict(source_holes=3, standalone=2, matched=3,
                                           missing=[], extra=[], outside=1)


def test_missing_duplicate_and_wrong_drill():
    cad = dict(holes=[drill(2,1), drill(8,3.3)])
    result = compare(board(),cad,2,8)
    assert result["matched"] == 1
    assert [d["reference"] for d in result["missing"]] == ["plain","H1"]
    assert result["extra"] == [(8,3,3.3,3.3)]


def test_ambiguous_and_invalid_inputs():
    with pytest.raises(ValueError,match="Ambiguous"):
        compare(board(),dict(holes=[drill(2,1),drill(2.001,1)]),2,8)
    with pytest.raises(ValueError,match="finite"):
        compare(board(),{},2,float("nan"))
    with pytest.raises(ValueError,match="No Eagle"):
        compare(ET.fromstring("<eagle><board/></eagle>"),{},2,8)
