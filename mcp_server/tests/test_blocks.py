"""Regression examples use the published catalogue and never regenerate CAD."""

import base64

import pytest

from boards.functional_blocks.mcp import working as library
from mcp_server.functions.compare_functional_blocks.working import working as compare
from mcp_server.functions.get_board_blocks.working import working as inspect
from mcp_server.functions.search_board_patterns.working import working as search


def test_pattern_search_matches_published_branches():
    records = library.catalogue()[0]
    from collections import Counter
    roots = Counter(r["pattern_lineage"][1] for r in records.values() if not r["classification_pending"])
    assert len(roots) == 24 and sum(roots.values()) == 1838
    for root, count in roots.items():
        assert search(pattern=root)["matching_boards"] == count
    for name in ("eink", "display/e_paper", "display/epaper", "e-paper"):
        assert search(pattern=name)["matching_boards"] == 15
    assert search(functions=["display/eink"])["matching_boards"] == 15
    assert search(pattern="sensor_breakout/i2c")["matching_boards"] == 331
    for branch, count in (("environmental", 102), ("environmental/humidity", 22),
                          ("optical", 105), ("optical/distance", 22),
                          ("optical/distance/time_of_flight", 22), ("motion/imu", 41)):
        assert search(pattern="sensor/" + branch)["matching_boards"] == count
    assert search(pattern="lighting/addressable")["matching_boards"] == 34


def test_catalogue_counts_and_cross_vendor_patterns():
    summary = library.summary()
    assert summary["boards"] == 1883
    assert summary["blocks"] == 36572
    result = search(pattern="sensor_breakout/i2c", query="bme680", status="complete")
    row = next(
        i
        for i in result["items"]
        if i["pattern"] == "board_pattern_sensor_environmental_multi_parameter"
    )
    assert {"adafruit", "sparkfun"} <= row["vendors"].keys()
    groups = search(group_by="function", query="bme680", limit=1)
    assert (
        groups["items"][0]["functional_block"]
        == "functional_block_sensor_environmental_bme680"
    )
    assert groups["next_offset"] == 1
    assert (
        search(group_by="function", query="bme680", limit=1, offset=1)["items"]
        != groups["items"]
    )


def test_board_wide_requirements_and_ancestry():
    items = search(
        group_by="board",
        functions=["sensor/environmental/bme680", "functional_block_level_translation"],
        vendor="adafruit",
        status="complete",
    )["items"]
    hit = next(i for i in items if i["board"] == "d42e21")
    assert hit["matching_blocks"] == ["B2", "B3"]
    assert not search(functions=["power"], query="d42e21")["matching_boards"]
    assert (
        search(query="d42e21", component="electronic_capacitor_0603_100_nano_farad")[
            "matching_boards"
        ]
        == 1
    )
    board = inspect(hit["project"])["board"]
    assert board["pattern_roles"]["definition"] == "board_pattern_sensor_environmental_multi_parameter"
    assert board["pattern_roles"]["required"]["functional_block_sensor"] == ["B3"]
    assert board["pattern_evidence"] is None
    assert board["pilot"] and board["pcb_current"]


def test_proposed_rules_preserve_original_placement():
    result = search(
        group_by="board", pattern="lighting/addressable_led", query="9cb623"
    )
    row = result["items"][0]
    assert row["pattern"] == "board_pattern_lighting_addressable_led"
    assert row["recorded_pattern"].startswith("board_pattern_lighting")
    assert not row["proposed_pattern"]
    board = inspect("5fe10d")["board"]
    rules = {m["path"][-1]: m for m in board["pattern_evidence"]["checks"]}
    assert rules["usb_c"]["qualifies"]
    assert not rules["addressable_led"]["qualifies"]
    assert rules["addressable_led"]["checks"]["external_pixel_command"] == []


def test_split_package_and_null_pins():
    assert [i["block"] for i in inspect("6afc22", reference="R1")["items"]] == [
        "B5",
        "B6",
    ]
    assert {t["pin"] for t in inspect("6afc22", "B5", reference="R1")["items"]} == {
        "1",
        "8",
    }
    assert {t["pin"] for t in inspect("6afc22", "B6", reference="R1")["items"]} == set(
        "234567"
    )
    assert not inspect("6afc22", reference="R1", net="INT2")["items"]
    first = inspect("5fe10d", "B1", reference="X6")
    assert first["next_offset"] == 15 and first["total"] == 16
    last = inspect("5fe10d", "B1", reference="X6", offset=first["next_offset"])
    assert last["next_offset"] is None
    mounting = next(t for t in first["items"] + last["items"] if t["pin"] == "M4")
    assert mounting["net"] is None and not mounting["listed_on_block_net"]


def test_explicit_nested_evidence_and_aliases():
    usb = inspect("5fe10d", "B1")
    assert usb["block"]["example_path"].startswith(
        "parts/functional_block_connector_usb/example/example_"
    )
    assert {c["harvest_match"] for c in usb["items"]} == {"matched", "candidate"}
    assert inspect("5fe10d", "B1", view="children")["items"][0]["refs"] == ["X6"]
    link = next(
        n
        for n in inspect("5fe10d", "B3", view="nets")["items"]
        if n["net"] == "Net-(B2-S)"
    )
    assert link["pcb_net"] == "N$1" and link["whole_net"]["length_mm"] > 0
    assert (
        "B5"
        in next(
            n for n in inspect("5fe10d", "B1", view="nets")["items"] if n["net"] == "D+"
        )["peer_blocks"]
    )


def test_same_example_can_have_different_placements():
    pair = compare("0c4fe4", "B3", "fc6419", "B3")
    assert pair["same_function"] and pair["same_example"]
    assert pair["signature_comparison"]["circuit"] == "same"
    assert pair["signature_comparison"]["placement"] == "different"
    assert pair["signature_comparison"]["routing"] == "unavailable"
    cross = compare("d42e21", "B3", "a1aca7", "B2")
    assert cross["same_function"] and not cross["same_example"]
    assert cross["extra_in_b"]


def test_empty_cases_and_bad_inputs(monkeypatch):
    for key, status in [("52f4eb", "non-electrical"), ("df9be8", "partial")]:
        result = inspect(key)
        assert result["board"]["status"] == status and result["board"]["reason"]
        assert result["total"] == 0
    with pytest.raises(ValueError):
        inspect("../6afc22")
    with pytest.raises(ValueError):
        inspect("6afc22", "B999")
    with pytest.raises(ValueError):
        search(limit=51)
    with pytest.raises(ValueError):
        search(group_by="missing")
    with pytest.raises(ValueError):
        inspect("d42e21", "B1", view="nets", reference="U1")
    monkeypatch.setitem(library.resolve("d42e21"), "analysis_sha256", "stale")
    with pytest.raises(ValueError, match="changed"):
        inspect("d42e21")


def test_discovery_and_diagram():
    from mcp_server.registry.working import discover, invoke, schemas

    server = discover()
    tools = {t["name"]: t for t in schemas(server)}
    for name in (
        "get_board_blocks",
        "search_board_patterns",
        "compare_functional_blocks",
    ):
        assert tools[name]["annotations"]["readOnlyHint"]
    assert (
        invoke(server, "get_board", {"identifier": "6afc22"})["functional_blocks"][
            "blocks"
        ]
        == 6
    )
    image = invoke(
        server,
        "get_board_image",
        {"identifier": "6afc22", "layer": "functional_blocks"},
    )
    assert base64.b64decode(image["content"][-1]["data"]).startswith(b"\x89PNG")
