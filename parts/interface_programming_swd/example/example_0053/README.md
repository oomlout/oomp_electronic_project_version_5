<!-- atlas-category:start -->
# SWD · Red Board Turbo

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0053 · 639bac

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP6 | CORTEX_DEBUGPTH | 2 → RX_LED/SWDIO, 4 → LED/SWCLK | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_1985/README.md) |
| U4 | ATSAMD21G-A | 45 → LED/SWCLK, 46 → RX_LED/SWDIO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Red Board Turbo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
