"""Run the intake bridge against small, isolated catalogue records."""

import json
from unittest.mock import patch

import yaml

from action_sync_component_catalog import compile_index
from boards.matching.working import rules
from kicad_agents.oomp_matching_agent import match_component, OompPartIndex


def add(parts, family, order, pins, variant="", **metadata):
    (row,) = [r for r in rules() if r["family"] == family and variant in r["oomp_id"]]
    record = parts / row["oomp_id"] / "working.yaml"
    record.parent.mkdir(parents=True, exist_ok=True)
    data = dict(
        part_number_manufacturer=order,
        pins={str(i): {} for i in range(pins)},
        **metadata,
    )
    record.write_text(yaml.safe_dump(data), encoding="utf8")
    return row["oomp_id"]


def component(value, footprint, count, symbol="", **properties):
    unit = {
        "library_id": symbol,
        "properties": {
            "Value": value,
            "Footprint": "working:" + footprint,
            **properties,
        },
    }
    pads = [dict(number=str(i + 1), type="smd") for i in range(count)]
    return dict(
        reference="U1",
        pcb=dict(library_id="working-import-fps:" + footprint, pads=pads),
        schematic=dict(units=[unit]),
    )


def test_index_tracks_intake_and_metadata(tmp_path):
    parts = tmp_path / "library/parts"
    cache = tmp_path / "local/index.json"
    identifier = add(parts, "BME280", "BME280", 8, part_number_jlcpcb="C92489")
    idx = compile_index(parts, cache)
    assert compile_index(parts, cache) == idx
    with (
        patch("project_config.COMPONENT_PARTS", parts),
        patch("action_sync_component_catalog.matching_index", return_value=idx),
    ):
        compiled = OompPartIndex(parts)
    direct = OompPartIndex(parts)
    assert direct.intake == compiled.intake
    sample = component("BME280", "LGA-8-2.5X2.5", 8, LCSC="C92489")
    assert match_component(compiled, sample)["oomp_id"] == identifier
    assert not match_component(compiled, component("BMP280", "LGA-8-2.5X2.5", 8))[
        "accepted"
    ]
    add(parts, "BME280", "BME280", 8, part_number_jlcpcb="C000")
    changed = compile_index(parts, cache)
    assert changed != idx
    assert not match_component(OompPartIndex(parts), sample)["accepted"]
    (parts / identifier / "working.yaml").unlink()
    add(parts, "BMP384", "BMP384", 10)
    replacement = compile_index(parts, cache)
    assert identifier not in replacement["identities"]
    assert replacement == json.loads(cache.read_bytes())
    assert match_component(OompPartIndex(parts), component("BMP384", "LGA-10", 10))[
        "accepted"
    ]


def test_mic5225_pin_four_and_voltage(tmp_path):
    expected = add(tmp_path, "MIC5225-3.3", "MIC5225-3.3YM5-TR", 5)
    add(tmp_path, "MIC5225-5.0", "MIC5225-5.0YM5-TR", 5)
    index = OompPartIndex(tmp_path)
    item = component("MIC5225-3.3V", "SOT23-5L", 5, "LP298XS")
    unit = item["schematic"]["units"][0]
    unit["pins"] = [
        dict(number=str(i), name=n)
        for i, n in enumerate(["VIN", "GND", "EN", "BYP", "VOUT"], 1)
    ]
    result = match_component(index, item)
    assert (
        result["oomp_id"] == expected and result["identity_scope"] == "generic_family"
    )
    item["pcb"]["pads"][3]["net"] = "BYPASS"
    result = match_component(index, item)
    assert not result["accepted"] and result["candidates"][0]["oomp_id"] == expected
    assert "pin 4" in result["reasons"][0]


def test_physical_variants_and_exclusions(tmp_path):
    so = add(tmp_path, "74HC4050", "74HC4050D,653", 16, "_soic_")
    ts = add(tmp_path, "74HC4050", "74HC4050PW,118", 16, "_tssop_")
    index = OompPartIndex(tmp_path)
    assert match_component(index, component("74HC4050", "SO16", 16))["oomp_id"] == so
    assert match_component(index, component("74HC4050", "TSSOP16", 16))["oomp_id"] == ts
    for item in [
        component("74HC4050D", "TSSOP16", 16),
        component("74HC4050", "SO16", 14),
        component("74HC4050", "SO16", 16, MPN="74HC4050PW,118"),
    ]:
        assert not match_component(index, item)["accepted"]
    item = component("74HC4050", "SO16", 16)
    assert match_component(index, item, blocked={"U1": "review"})["status"] == "blocked"
    assert match_component(index, item, overrides={"U1": ts})["oomp_id"] == ts
    item["pcb"]["attributes"] = ["dnp"]
    assert match_component(index, item)["status"] == "not_applicable"


def test_switch_hints_and_conflicts(tmp_path):
    identifier = add(tmp_path, "KMR2", "KMR221NGLFS", 2)
    index = OompPartIndex(tmp_path)
    res = match_component(index, component("KMR2", "BTN_KMR2_4.6X2.8", 4))
    assert not res["accepted"] and res["candidates"][0]["oomp_id"] == identifier
    assert not match_component(index, component("KMR2", "BTN_RKB2_4.6X2.8", 4))[
        "accepted"
    ]


def test_tantalum_voltage_is_required(tmp_path):
    add(tmp_path, "10 uF 16 V 10% tantalum EIA 3216", "TAJA106K016RNJ", 2)
    index = OompPartIndex(tmp_path)
    for volts in (10, 16):
        item = component("10uF", "EIA3216", 2, f"10UF-{volts}V-10%(TANT)")
        assert match_component(index, item)["accepted"] == (volts == 16)


def test_imported_duplicates_tabs_and_reference_hints(tmp_path):
    add(tmp_path, "MBR0530", "MBR0530T1G", 2)
    add(tmp_path, "MAX98357A", "MAX98357AETE+T", 17)
    add(tmp_path, "SSSS811101", "SSSS811101", 3)
    index = OompPartIndex(tmp_path)
    item = component("MBR0530", "SOD-123", 2)
    item["pcb"]["library_id"] += "_1"
    assert match_component(index, item)["accepted"]
    item["pcb"]["library_id"] += "_1"
    assert not match_component(index, item)["accepted"]
    item = component("MAX98357A", "QFN16_3MM", 17)
    item["reference"] = "RIGHTAMP0"
    assert match_component(index, item)["inferred"]["kind"] == "ic"
    item = component("SSSS811101", "SPDT_SMT_SSSS811101", 7)
    assert not match_component(index, item)["accepted"]
    for pad, number in zip(item["pcb"]["pads"], "A B C SUP1 SUP2 SUP3 SUP4".split()):
        pad["number"] = number
    assert match_component(index, item)["accepted"]


def test_catalogue_distributor_and_merged_contacts(tmp_path):
    add(
        tmp_path,
        "C165948",
        "TYPE-C-31-M-12",
        16,
        distributors=[dict(key="lcsc", part_number="C165948")],
    )
    index = OompPartIndex(tmp_path)
    item = component("USB C", "USB_C_CUSB31-CFM2AX-01-X", 16, LCSC="C165948")
    assert not match_component(index, item)["accepted"]
    names = "A1B12 A4B9 A5 A6 A7 A8 B1A12 B4A9 B5 B6 B7 B8 M1 M2 M3 M4".split()
    for pad, number in zip(item["pcb"]["pads"], names):
        pad["number"] = number
        if number.startswith("M"):
            pad["type"] = "thru_hole"
    assert match_component(index, item)["identity_scope"] == "exact_order"
    item["schematic"]["units"][0]["properties"]["LCSC"] = "C01234"
    assert not match_component(index, item)["accepted"]


def test_specific_diode_review_precedes_generic_substitute(tmp_path):
    target = add(tmp_path, "PMEG4005EJ", "PMEG4005EJ,115", 2)
    generic = tmp_path / "electronic_diode_schottky_sod_323_bat54w" / "working.yaml"
    generic.parent.mkdir()
    generic.write_text(
        yaml.safe_dump(
            {
                "taxonomy_2": "diode",
                "generic_match": dict(
                    values=["PMEG4005EJ"],
                    symbols=["Device:D_Schottky"],
                    footprints=["SOD-323"],
                ),
            }
        )
    )
    item = component("PMEG4005EJ", "SOD-323", 2, "Device:D_Schottky")
    result = match_component(OompPartIndex(tmp_path), item)
    assert not result["accepted"] and result["candidates"][0]["oomp_id"] == target


def test_rules_invalidate_cached_index(tmp_path, monkeypatch):
    from boards.matching import working as intake

    parts = tmp_path / "library/parts"
    cache = tmp_path / "cache/index.json"
    identifier = add(parts, "BME280", "BME280", 8)
    scratch = tmp_path / "rules.csv"
    source = intake.RULES.read_bytes()
    scratch.write_bytes(source.splitlines(keepends=True)[0])
    monkeypatch.setattr(intake, "RULES", scratch)
    before = compile_index(parts, cache)
    assert not before["identities"]
    scratch.write_bytes(source)
    after = compile_index(parts, cache)
    assert after["rule_hash"] != before["rule_hash"]
    assert identifier in after["identities"]


def test_all_targets_only_boards_and_continues(tmp_path, monkeypatch):
    from boards.build import working
    import action_sync_component_catalog as sync
    import sys

    visited = []
    for name in (
        "oomp_project_github_b",
        "functional_block_example",
        "oomp_project_github_a",
    ):
        directory = tmp_path / "config/part_details" / name
        directory.mkdir(parents=True)
        (directory / "working.yaml").write_text("{}")

    def fake_build(root, key, **options):
        visited.append(key)
        assert not options["assets_only"] and not options["force"]
        if key.endswith("_a"):
            raise ValueError("local change")
        return "ready"

    monkeypatch.setattr(working, "ROOT", tmp_path)
    monkeypatch.setattr(working, "build", fake_build)
    monkeypatch.setattr(
        sync, "matching_index", lambda: {"part_ids": ["electronic_test"]}
    )
    monkeypatch.setattr(sys, "argv", ["make.bat", "all"])
    assert working.main() == 1
    assert visited == ["oomp_project_github_a", "oomp_project_github_b"]


def test_preserve_reference_and_manual_sections(tmp_path, monkeypatch):
    from boards.build.matches import working

    section = "## Component matching\n\nOOMP matched **0 of 1**\n\n[Per-reference match evidence](url)\n"
    square = "<!-- square:start -->\n| [B1 · Sensor](url)<br>Sensor | U1 BME280 (unmatched) |\n<!-- square:end -->"
    board = tmp_path / "board"
    page = board / "README.md"
    matches = board / "oomp_normalized/oomp/matches.json"
    matches.parent.mkdir(parents=True)
    (board / "data_not_in_git").mkdir()
    matches.write_text(
        json.dumps(
            {
                "references": {
                    "U1": {"accepted": True, "oomp_id": "electronic_sensor_bme280"}
                }
            }
        )
    )
    monkeypatch.setattr(
        working, "board_readme", lambda *_: section.replace("0 of 1", "1 of 1")
    )
    page.write_text(
        "Personal notes\n" + section + square + "\nMy notes", encoding="utf8"
    )
    working.refresh_matches(board)
    after = page.read_text("utf8")
    assert after.startswith("Personal notes") and after.endswith("My notes")
    assert (
        "1 of 1" in after
        and "[U1 BME280](https://oom.lt/electronic_sensor_bme280)" in after
    )
    working.refresh_matches(board)
    assert page.read_text("utf8") == after
