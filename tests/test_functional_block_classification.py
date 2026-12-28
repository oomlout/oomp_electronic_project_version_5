"""Regression cases for the public connector and board-pattern hierarchy."""

import json
from boards.functional_blocks.circuits.working import published
from boards.functional_blocks.connectors.working import geometry, purpose
from boards.functional_blocks.examples.working import MAKERS, PARTS, NAV
from boards.functional_blocks.mcp.working import search
from boards.functional_blocks.pattern_examples.working import tree


def test_measured_formats():
    def get(k, b):
        return published()[k]["connectors"][b][0]

    swd = get("1452b7", "B26")
    assert (swd["role"], swd["contacts"], swd["pitch_mm"], swd["rows"]) == (
        "swd",
        10,
        1.27,
        "dual_row",
    )
    assert swd["path"] == [
        "functional_block",
        "connector",
        "swd",
        "header",
        "1_27_mm",
        "dual_row",
    ]
    assert get("6e8748", "B6")["pitch_mm"] == 2.54
    assert get("c0e8d2", "B9")["role"] == "arduino_shield"
    assert get("c0e8d2", "B9")["rows"] == "multi_bank"
    assert get("d42e21", "B1")["path"][-4:] == ["i2c", "jst", "sh", "1_mm"]
    assert get("1452b7", "B4")["series"] is None
    assert get("abac98", "B1")["role"] == "power_and_data"
    combo = get("555b81", "B5")
    assert (combo["ref"], combo["rows"], combo["pitch_mm"], combo["contacts"]) == (
        "JP6",
        "single_row",
        2.54,
        6,
    )
    assert not any(
        c["rows"] == "dual_row" and c["footprint"].startswith("1X")
        for d in published().values()
        for cs in d["connectors"].values()
        for c in cs
    )


def test_pitch_and_purpose_require_evidence():
    def pitch(d):
        return geometry(
            [dict(number=str(i + 1), xy_mm=[d * i, 0]) for i in range(4)], "1X04"
        )[1]

    for d in (1.25, 1.27, 2.5, 2.54):
        assert pitch(d) == d
    assert pitch(1.26) is None
    assert geometry([dict(number="1", xy_mm=[0, 0])], "1X01") == (1, None, None)
    for nets, expected in (
        (["GND", "VIN"], "power"),
        (["GND", "CLK"], "data"),
        (["GND", "VIN", "CLK"], "power_and_data"),
        (["GPIO2", "GND"], "gpio"),
        (["GND", "Net-(J1-2)"], "unclassified"),
    ):
        assert purpose([], nets, "connector/header", False) == expected


def test_pattern_provenance_and_examples():
    members, _, direct = tree()
    assert len(members) == 555
    rows = [r for v in direct.values() for r in v]
    assert (
        len({r["board"] for r in rows})
        == len({r["address"] for r in rows})
        == len(rows)
        == 1883
    )
    assert all(MAKERS.isdisjoint(p) for p in members)
    i2c = direct[("board_pattern", "sensor_breakout", "i2c")]
    assert {"adafruit", "sparkfun"} <= {r["vendor"] for r in i2c}
    for k in ("d42e21", "a1aca7"):
        dest = next(r["address"] for r in i2c if r["board"] == k)
        assert json.loads((PARTS / dest / "working.yaml").read_bytes())["board"] == k
        assert dest.startswith("board_pattern_sensor_breakout_i2c/example/example_")
    assert not (NAV / "board_pattern/sensor_breakout/i2c/sparkfun").exists()


def test_mcp_connector_filter():
    hits = search(
        "1452b7",
        "board",
        "",
        ["connector/swd/header/1_27_mm/dual_row"],
        "",
        "",
        "",
        0,
        10,
    )
    assert "B26" in hits["items"][0]["matching_blocks"]
