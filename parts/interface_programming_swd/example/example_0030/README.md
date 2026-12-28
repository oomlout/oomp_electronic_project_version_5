<!-- atlas-category:start -->
# SWD · Red Board Artemis Nano

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0030 · 3547f8

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | CORTEX_DEBUG | 2 → SWDIO, 4 → SWDCK | Signal names on the same connector | [B35](../../../functional_block_connector_header_swd/example/example_0017/README.md) |
| U1 | ARTEMIS_MODULESMD | SWDCK → SWDCK, SWDIO → SWDIO | Signal names on the same device | [B8](../../../functional_block_controller_module_artemis/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Red Board Artemis Nano](summary.svg)](summary.svg)
<!-- atlas-category:end -->
