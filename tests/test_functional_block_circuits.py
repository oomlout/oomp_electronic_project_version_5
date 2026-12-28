"""Guard the distinction between rail bypass, IC support and a power supply."""

import csv
import json
from collections import Counter
from xml.etree import ElementTree

from boards.functional_blocks.circuits.working import (
    load_analysis,
    project,
    published,
    support,
)
from boards.functional_blocks.examples.working import lookup, PARTS, NAV
from boards.functional_blocks.squares.working import CAT, read_board
from boards.functional_blocks.mcp.working import ancestry


def source(key):
    with (CAT / "reconciliation/boards.csv").open(encoding="utf-8-sig") as stream:
        row = next(r for r in csv.DictReader(stream) if r["short"] == key)
    return load_analysis(row), read_board(row)


def test_adc_number_and_projection():
    legacy = "functional_block_analog_adc_sparkfun_spar_6e8748"
    dest = lookup()[legacy]
    assert dest == "functional_block_analog_adc/example/example_0001"
    assert not (NAV / "functional_block/analog/adc/sparkfun").exists()
    assert (NAV / "functional_block/analog/adc/README.md").is_file()
    d, web = source("6e8748")
    output = project(d, web)
    from boards.functional_blocks.patterns.identity import addresses

    addresses({"6e8748": output}, verify=True)
    assert json.loads(json.dumps(output)) == published()["6e8748"]
    assert Counter(i for group in output["groups"] for i in group["ids"]) == Counter(
        b["id"] for b in d["blocks"]
    )
    assert {
        c["reference"]: c["owner"]
        for children in output["support"].values()
        for c in children
    } == {"C9": "U106", "C10": "U104", "C11": "U105"}
    assert all(
        c["basis"] == "inferred"
        for children in output["support"].values()
        for c in children
    )
    assert [g["detail"] for g in output["groups"] if g["role"] == "power_supply"] == [
        "8 × 4.7uF"
    ]
    assert ancestry("power_supply/bypass") == ("functional_block_power_supply_bypass",)
    assert "functional_block_power_supply" in ancestry("power_supply/linear_regulator")
    rec = json.loads((PARTS / dest / "working.yaml").read_bytes())
    assert rec["legacy_id"] == legacy
    item = rec["layouts"][0]["occurrences"][0]
    assert item["bypass"] == output["support"]["B5"]
    assert item["references"] == ["U106"]
    svg = " ".join(ElementTree.parse(PARTS / dest / "circuit.svg").getroot().itertext())
    assert all(s in svg for s in ["U106", "AD7680", "AD7940", "inferred", "C9"])


def test_power_rails_and_role_are_not_guessed():
    for board, ic, rail, cap in [
        ("d42e21", "U2", "VCC", "C2"),
        ("abac98", "U2", "5.0V", "C1"),
    ]:
        d, web = source(board)
        caps = support(d)["B4"]
        assert [
            (c["owner"], c["role"], c["rail"], c["reference"], c["basis"]) for c in caps
        ] == [
            (ic, "Input bypass", rail, cap, "recorded"),
            (ic, "Output bypass", "3.3V", "C3", "recorded"),
        ]
        assert caps == published()[board]["support"]["B4"]
        for p in d["components"][cap]["pins"]:
            if p["net"] == "GND":
                p["net"] = "OTHER"
        assert [c["reference"] for c in support(d)["B4"]] == ["C3"]


def test_near_tie_or_missing_placement_does_not_attach():
    d, _ = source("6e8748")

    def supply_pad(ref):
        return next(x for x in d["components"][ref]["pads"] if x["net"] == "3.3V")

    supply_pad("U105")["xy_mm"] = supply_pad("U106")["xy_mm"]
    assert not any(c["reference"] == "C9" for cs in support(d).values() for c in cs)
    supply_pad("C10").pop("xy_mm")
    assert not any(c["reference"] == "C10" for cs in support(d).values() for c in cs)
