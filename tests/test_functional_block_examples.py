import pytest
from boards.functional_blocks.examples.working import (
    canonical,
    numbered,
    uid,
    group_layouts,
    relative,
    lookup,
    folder,
)


def test_nested_technical_criteria_survive():
    parent = (
        "functional_block",
        "power_supply",
        "linear_regulator",
        "3_3_volt",
        "ap2112k",
    )
    paths = [
        parent + ("sparkfun", "serial_basic", "spar_14050"),
        parent + ("adafruit", "stemma_qt", "adaf_4681"),
    ]
    assert {canonical(p) for p in paths} == {parent}
    a, b = paths
    nums = numbered({uid(a): a}, {})
    expanded = numbered({uid(b): b}, nums)
    assert expanded[uid(a)] == uid(parent) + "/example/example_0001"
    assert expanded[uid(b)] == uid(parent) + "/example/example_0002"
    assert numbered({uid(p): p for p in paths}, expanded) == expanded
    assert (
        canonical(
            (
                "functional_block",
                "power_supply",
                "linear_regulator",
                "ap2112k",
                "adafruit",
                "adaf_5fe10d",
            )
        )
        != parent
    )


def test_reject_unrecognised_or_ambiguous_source():
    with pytest.raises(ValueError):
        canonical(
            ("functional_block", "power_supply", "linear_regulator", "odd_maker", "abc")
        )
    with pytest.raises(ValueError):
        canonical(
            (
                "functional_block",
                "power_supply",
                "linear_regulator",
                "adafruit",
                "sparkfun",
                "abc",
            )
        )


def test_shared_example_separate_layout():
    hits = [
        dict(layout="layout_001", signatures={"placement": x})
        for x in ["alpha", "alpha", "beta"]
    ]
    groups = group_layouts(hits)
    assert len(groups) == 2
    assert groups[0][0] != groups[1][0]
    assert sum(len(g[2]) for g in groups) == 3


def test_lookup_and_source_folders():
    old = "functional_block_controller_microcontroller_ch552_adafruit_adaf_5fe10d"
    assert relative(old).startswith(
        "functional_block_controller_microcontroller_ch552/example/example_"
    )
    assert folder(old).is_dir()
    assert (
        relative("functional_block_power_supply_linear_regulator_ap2112k_adafruit")
        == "functional_block_power_supply_linear_regulator_ap2112k"
    )
    assert len(set(lookup().values())) == len(lookup())


def test_search_can_reuse_its_own_example_path():
    from mcp_server.functions.search_functional_blocks.working import working

    old = "functional_block_controller_microcontroller_ch552_adafruit_adaf_5fe10d"
    query = working(board="5fe10d", part=old)
    row = query["items"][0]
    assert row["example_path"] == "parts/" + relative(old) + "/README.md"
    assert working(board="5fe10d", part=row["example_path"]) == query
    assert working(board="5fe10d", part=relative(old)) == query
    assert (
        working(board="5fe10d", part=row["functional_block"])["total"] >= query["total"]
    )


def test_pattern_render_preserves_square_section():
    from boards.functional_blocks.patterns.working import publish
    from boards.functional_blocks.examples.working import PARTS

    source = (PARTS / "board_pattern" / "README.md").read_text("utf8")
    assert (
        source.count("<!-- square:start -->")
        == source.count("<!-- square:end -->")
        == 1
    )
    publish(write=False)
