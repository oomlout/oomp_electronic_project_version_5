"""Fabricated features must agree between the matcher and assembly export."""

import pytest

from boards.matching import working as matching

from boards.cad.features.working import fabricated_contact_reason
from kicad_agents.oomp_matching_agent import (
    board_feature_reason,
    component_fields,
    match_component,
)
from kicad_agents.production_jlc_agent import _automatic_skip_reasons


def land(number="1", x=1.016, y=1.016, **more):
    return (
        dict(
            number=number,
            type="smd",
            size=dict(x=x, y=y),
            layers=["B.Cu", "B.Mask"],
            net="SDA",
        )
        | more
    )


def footprint(package, *pads):
    return dict(library_id="working-import-fps:" + package, value="TP", pads=list(pads))


@pytest.mark.parametrize(
    "pcb",
    [
        footprint("TESTPOINT-1.0MM", land()),
        footprint("B1,27", land("TP", 1.27, 1.27)),
        footprint("PAD_05_03X2_TP_NO4", *(land(n, 1.27, 1.27) for n in "12356")),
        footprint("CAPTOUCH_5SLIDER", *(land(f"P${n}", 1.27, 1.27) for n in "12345")),
        footprint("2PT_GND_TIE_SMALL", *(land(n, 0.5, 0.5) for n in ("P$1", "P$2"))),
        footprint(
            "SMT-JUMPER_2_NC_PASTE_NO-SILK",
            *(land(n, 0.635, 1.27, layers=["F.Cu", "F.Mask", "F.Paste"]) for n in "12"),
        ),
        footprint(
            "PETAL-MEDIUM-2SIDE_1",
            land("1", 3.81, 3.81, type="thru_hole", drill=dict(diameter=2.794)),
        ),
    ],
)
def test_fabricated_features_skip_both_outputs(pcb):
    component = {"reference": "X1", "pcb": pcb}
    reason = fabricated_contact_reason(component_fields(component), pcb)
    assert reason
    result = match_component(None, component)
    assert result["status"] == "not_applicable"
    assert result["oomp_id"] is None
    assert result["reasons"] == [reason] == _automatic_skip_reasons("X1", pcb)


@pytest.mark.parametrize(
    "pcb",
    [
        footprint("TESTPOINT_SMT", land("P$1", 4.7, 3.4)),
        footprint(
            "TESTPOINT_SMT", land("P$1", 4.7, 3.4, layers=["F.Cu", "F.Mask", "F.Paste"])
        ),
        footprint("TESTPOINT-1.0MM", land(layers=["F.Cu", "F.Mask", "F.Paste"])),
        footprint("TESTPOINT-1.0MM", land(layers=[])),
        footprint("TESTPOINT-1.0MM", land(type="thru_hole", drill=dict(diameter=0.5))),
        footprint("TESTPOINT-1.0MM", land(x=3)),
        footprint("TESTPOINT-1.0MM", land(), land("2")),
        footprint("2X3_POGO", *(land(n, 1.27, 1.27) for n in "123456")),
        footprint("PAD_05_03X2_TP_NO4", *(land(n, 1.27, 1.27) for n in "12345")),
    ],
)
def test_testpoint_reference_alone_cannot_hide_hardware(pcb):
    fields = component_fields({"reference": "TP1", "pcb": pcb})
    assert not board_feature_reason(fields, pcb)
    assert not _automatic_skip_reasons("TP1", pcb)


def test_automatic_feature_rules_invalidate_the_matching_index(tmp_path, monkeypatch):
    path = tmp_path / "features.py"
    monkeypatch.setattr(matching, "FEATURE_RULES", path)
    path.write_text("version = 1")
    before = matching.rule_hash(tmp_path)
    assert matching.rule_hash(tmp_path) == before
    path.write_text("version = 2")
    assert matching.rule_hash(tmp_path) != before


def test_assembly_evidence_vetoes_probe_inference():
    pcb = footprint("TESTPOINT-1.0MM", land())
    fields = component_fields({"reference": "TP1", "pcb": pcb})
    assert not board_feature_reason(dict(fields, mpn="5016"), pcb)
    assert not board_feature_reason(dict(fields, manufacturer="Example"), pcb)
