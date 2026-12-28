import csv
import json
from collections import Counter
from copy import deepcopy

import pytest
import yaml

from boards.matching.variants.report import OUT
from boards.matching.variants.working import (
    POLICY,
    assess,
    evidence_unit,
    layout,
    signatures,
)
from boards.matching.working import prepare, resolve
from kicad_agents.production_jlc_agent import _project_match_map


def fixture(family):
    spec = POLICY[family]
    slide = spec["form"] == "DPDT"
    x, y = [i / 2 for i in spec["span"]]
    cols = (-x, 0, x) if slide else (-x, x)
    pins = list("123456") if slide else ["A", "A'", "B", "B'"]
    nets = list("ABCDEF") if slide else ["GND", "GND", "SIG", "SIG"]
    pads = []
    for (cx, cy), pin, net in zip(
        [(xx, yy) for yy in (-y, y) for xx in cols], pins, nets
    ):
        pads.append(
            {
                "number": pin,
                "net": net,
                "local_position": {"x": cx, "y": cy, "rotation": 90},
                "type": "smd",
                "shape": "rect",
                "size": {"x": spec["pad"][0], "y": spec["pad"][1]},
            }
        )
    if slide:
        for cx in (-1.5, 1.5):
            pads.append(
                {
                    "number": "",
                    "local_position": {"x": cx, "y": 0, "rotation": 90},
                    "type": "np_thru_hole",
                    "shape": "circle",
                    "size": {"x": 1, "y": 1},
                    "drill": {"diameter": 0.85},
                }
            )
    pcb = {
        "library_id": spec["footprints"][0],
        "side": "front",
        "pads": pads,
        "position": {"rotation_kicad": 90},
    }
    unit = {
        "library_id": "AYZ0202" if slide else spec["symbols"][0],
        "pins": [
            {"number": i, "name": n}
            for i, n in zip(pins, pins if slide else ["P", "P1", "S", "S1"])
        ],
    }
    info = {"order": spec["order"], "pins": 6 if slide else 2, "drawing_verified": True}
    return [
        family,
        info,
        pcb,
        unit,
        {"available": True, "comparisons": [{"status": "agree"} for p in pins]},
    ]


@pytest.mark.parametrize("family", ["KMR2", "EVQ-Q2", "AYZ0202", "RKB2"])
def test_contact_match_requires_current_evidence(family):
    args = fixture(family)
    match = assess(*args)
    assert match["decision"] == "family" and not match["order_confirmed"]
    args[1]["drawing_verified"] = False
    assert assess(*args)["decision"] == "review"
    args[1]["drawing_verified"] = True
    args[2]["side"] = "back"
    assert assess(*args)["decision"] == "review"
    args[2]["side"] = "front"
    args[-1]["comparisons"][0]["status"] = "disagree"
    assert assess(*args)["decision"] == "conflict"


def test_duplicate_contacts_and_tactile_land_dimensions():
    args = fixture("KMR2")
    args[2]["pads"][0]["net"] = "different"
    assert assess(*args)["decision"] == "conflict"
    args[2]["pads"][0]["net"] = "GND"
    for pad in args[2]["pads"]:
        pad["size"]["y"] = 0.9
    assert assess(*args)["footprint"] == "probable"
    assert assess(*args)["decision"] == "family"
    args = fixture("EVQ-Q2")
    for pad in args[2]["pads"]:
        pad["size"]["y"] = 1.2
    assert assess(*args)["decision"] == "family"
    args[2]["library_id"] = "EVQ-Q2_SMALLER"
    assert assess(*args)["footprint"] == "probable"
    args[2]["library_id"] = "EVQ-Q2_UNKNOWN"
    assert assess(*args)["decision"] == "review"


def test_probable_boundaries_and_no_order_upgrade():
    family, info, pcb, unit, check = fixture("EVQ-Q2")
    pcb["library_id"] = "EVQ-Q2_SMALLER"
    for pad in pcb["pads"]:
        pad["local_position"]["x"] *= 3.1 / 3.4
        pad.update(shape="roundrect", size={"x": 1.92, "y": 1.4})
    fields = {
        "value": info["order"],
        "footprint": pcb["library_id"],
        "mpn": "",
        "manufacturer": "",
        "library_id": unit["library_id"],
    }
    intake = prepare({POLICY[family]["oomp_id"]: info})
    result = resolve(intake, fields, pcb, unit, check)
    assert result["accepted"] and result["identity_scope"] == "generic_family"
    review = result["variant_review"]
    assert review["footprint"] == "probable" and not review["order_confirmed"]
    assert review["deviations"] == {
        "x_mm": 0.3,
        "y_mm": 0,
        "w_percent": 40,
        "h_percent": 40,
    }
    for key, value in (("x", 1.91999), ("y", 1.40001)):
        bad = deepcopy(pcb)
        bad["pads"][0]["size"][key] = value
        assert assess(family, info, bad, unit, check)["decision"] == "review"
    for pad in pcb["pads"]:
        pad["local_position"]["x"] *= 3.0999 / 3.1
    assert (
        assess(family, info, pcb, unit, check)["footprint"]
        == "different contact centres"
    )


def test_probable_still_requires_complete_evidence():
    args = fixture("KMR2")
    pcb = args[2]
    pcb["library_id"] = "BTN_KMR2_SLIM"
    assert assess(*args)["decision"] == "family"
    pcb["side"] = "back"
    assert assess(*args)["decision"] == "review"
    pcb["side"] = "front"
    pcb["pads"][0]["shape"] = "oval"
    assert assess(*args)["decision"] == "review"
    pcb["pads"][0]["shape"] = "rect"
    args[1]["drawing_verified"] = False
    assert assess(*args)["decision"] == "review"
    args[1]["drawing_verified"] = True
    args[4]["comparisons"][0]["status"] = "disagree"
    assert assess(*args)["decision"] == "conflict"


def test_split_eg1390_and_locating_drill_limit():
    args = fixture("EG1390")
    for p, pin in zip(args[2]["pads"], POLICY["EG1390"]["terminals"]):
        p["number"] = pin
    units = [
        {
            "library_id": "DPDT-EG1390",
            "pins": [{"number": k + i, "name": k} for k in "OPS"],
        }
        for i in "12"
    ]
    args[3] = units[0]
    assert assess(*args)["decision"] == "review"
    args[3] = evidence_unit("EG1390", units[0], units)
    args[2]["pads"][-1]["drill"]["diameter"] = 1.0
    assert assess(*args)["decision"] == "family"
    args[2]["pads"][-1]["drill"]["diameter"] = 1.01
    assert assess(*args)["decision"] == "review"


def test_alternate_diode_polarity_and_evidence():
    spec = POLICY["MBR0540"]
    info = {"order": spec["order"], "pins": 2, "drawing_verified": True}
    pcb = {
        "side": "front",
        "library_id": "SOD-123FL",
        "pads": [
            {
                "number": k,
                "net": k,
                "local_position": {"x": x, "y": 0},
                "size": {"x": 0.91, "y": 1.22},
                "shape": "rect",
                "type": "smd",
            }
            for k, x in zip("CA", (-1.6375, 1.6375))
        ],
    }
    unit = {"pins": [{"number": k, "name": k} for k in "CA"]}
    check = {
        "available": True,
        "comparisons": [{"status": "agree", "pin_or_pad_number": "C"}],
    }
    assert assess("MBR0540", info, pcb, unit, check)["decision"] == "family"
    unit["pins"][0]["name"] = "A"
    assert assess("MBR0540", info, pcb, unit, check)["decision"] == "review"


def test_slide_holes_and_unused_pole_are_independent():
    args = fixture("AYZ0202")
    bad = deepcopy(args)
    bad[2]["pads"][-1]["drill"]["diameter"] = 1.0
    assert assess(*bad)["decision"] == "review"
    args[3]["pins"] = args[3]["pins"][:3]
    assert assess(*args)["decision"] == "review"


def test_usb_split_unit_requires_disjoint_pin_sets_and_same_symbol():
    units = [
        {"library_id": "USB_W_SHIELD_V2", "pins": [{"number": k} for k in keys]}
        for keys in (
            ["BASE@1", "BASE@2", "SPRT@1", "SPRT@2", "SPRT@3", "SPRT@4"],
            ["D+", "D-", "GND", "ID", "VBUS"],
        )
    ]

    def merged():
        return evidence_unit("4UCONN-20329", units[0], units)["pins"]

    assert len(merged()) == 11
    units[1]["library_id"] = "OTHER"
    assert len(merged()) == 6
    units[1]["library_id"] = units[0]["library_id"]
    units[1]["pins"][0]["number"] = "BASE@2"
    assert len(merged()) == 6


def test_layout_dedup_does_not_reuse_net_decision():
    pcb = fixture("KMR2")[2]
    initial = signatures(layout(pcb))
    for p in pcb["pads"]:
        p["local_position"]["x"] += 10
        p["net"] = "other_" + p["net"]
    assert signatures(layout(pcb)) == initial
    pcb["pads"][0]["net"] = "another"
    geom, topo = signatures(layout(pcb))
    assert geom == initial[0] and topo != initial[1]


def test_representative_does_not_supply_purchase_code(tmp_path):
    gen = tmp_path / "generated_data"
    gen.mkdir()
    component = {
        "reference": "SW1",
        "oomp": {
            "accepted": True,
            "oomp_id": "electronic_switch",
            "variant_review": {"order_confirmed": False},
        },
    }
    (gen / "project.json").write_text(json.dumps({"components": [component]}))
    refs = [{"reference": "SW1", "library_id": "OOMP:electronic_switch"}]
    assert _project_match_map(tmp_path, {}, refs) == {}
    assert _project_match_map(
        tmp_path, {"project_match_overrides": {"SW1": "reviewed"}}, refs
    ) == {"SW1": "reviewed"}


def test_all_pilot_decisions_are_traceable():
    rows = list(csv.DictReader((OUT / "placements.csv").open(encoding="utf8")))
    all_switches = rows
    rows = [r for r in rows if r["family"] in {"KMR2", "EVQ-Q2", "AYZ0202"}]
    assert Counter(r["decision"] for r in rows) == {
        "family": 255,
        "review": 45,
        "conflict": 6,
    }
    assert len({(r["board"], r["reference"]) for r in rows}) == 306
    assert Counter(r["family"] for r in rows) == {
        "KMR2": 145,
        "EVQ-Q2": 80,
        "AYZ0202": 81,
    }
    assert len({r["board"] for r in rows}) == 226
    assert all(
        r["contacts"] == "consistent"
        and r["footprint"] in ("nominal", "minimum met", "probable")
        for r in rows
        if r["decision"] == "family"
    )
    assert len({r["geometry"] for r in rows}) == 18
    assert len({r["wiring"] for r in rows}) == 46
    for r in all_switches:
        folder = OUT / r["family"].lower().replace("-", "_") / r["geometry"]
        assert (folder / f"wiring_{r['wiring']}.png").is_file()
    packets = []
    for path in OUT.glob("*/*/decision.yaml"):
        packets.extend(yaml.safe_load(path.read_bytes())["decisions"])
    assert sorted(
        (r["board"], r["reference"], r["decision"]) for r in all_switches
    ) == sorted((r["board"], r["reference"], r["decision"]) for r in packets)
    packages = list(csv.DictReader((OUT / "packages.csv").open(encoding="utf8")))
    assert len(packages) == 163
    assert Counter(r["family"] for r in packages if r["decision"] == "family") == {
        "4UCONN-20329": 74,
        "AR1100": 6,
        "BAS16": 3,
        "MBR0540": 1,
    }
    assert Counter(r["decision"] for r in all_switches + packages) == {
        "family": 380,
        "review": 126,
        "conflict": 8,
    }
    for row in all_switches + packages:
        if row["decision"] == "family":
            assert row["contacts"] == "consistent" and row["side"] == "front"
            assert row["order_confirmed"] == "False"
            assert max(float(row[k]) for k in ("x_mm", "y_mm")) <= 0.3
            assert max(float(row[k]) for k in ("w_percent", "h_percent")) <= 40
