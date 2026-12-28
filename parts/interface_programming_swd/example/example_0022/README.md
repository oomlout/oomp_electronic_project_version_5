<!-- atlas-category:start -->
# SWD · Artemis Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0022 · 267692

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | CORTEX_DEBUG | 2 → SWDIO, 4 → SWDCK | Signal names on the same connector | [B25](../../../functional_block_connector_header_swd/example/example_0015/README.md) |
| U3 | ARTEMIS_MODULESMD | SWDCK → SWDCK, SWDIO → SWDIO | Signal names on the same device | [B9](../../../functional_block_controller_module_artemis/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Artemis Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
