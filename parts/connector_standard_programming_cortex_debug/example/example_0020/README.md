<!-- atlas-category:start -->
# Cortex debug · Red Board Turbo

[Atlas](../../../../navigation/atlas/README.md) / [Connector standard](../../../connector_standard/README.md) / [Programming connectors](../../../connector_standard_programming/README.md) / [Cortex debug](../../README.md)

connector_standard_programming_cortex_debug · example_0020 · 639bac

A compact two-by-five debug header. Inspect SWD or JTAG pin assignments and target reference.

[Board overview](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP6 | CORTEX_DEBUGPTH | 1 → 3.3V, 2 → RX_LED/SWDIO, 3 → GND, 4 → LED/SWCLK, 5 → GND, 10 → ~{RESET} | Ten contacts and debug signals. Check header orientation | [B26](../../../functional_block_connector_header/example/example_1985/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![Cortex debug on Red Board Turbo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
