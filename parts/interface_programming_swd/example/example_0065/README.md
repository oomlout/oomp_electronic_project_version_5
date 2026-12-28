<!-- atlas-category:start -->
# SWD · Red Board Artemis

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0065 · 738ab1

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | CORTEX_DEBUG | 2 → SWDIO, 4 → SWDCK | Signal names on the same connector | [B39](../../../functional_block_connector_header/example/example_2086/README.md) |
| U1 | ARTEMIS_MODULESMD | SWDCK → SWDCK, SWDIO → SWDIO | Signal names on the same device | [B6](../../../functional_block_controller_module_artemis/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Red Board Artemis](summary.svg)](summary.svg)
<!-- atlas-category:end -->
