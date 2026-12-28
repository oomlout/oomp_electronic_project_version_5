<!-- atlas-category:start -->
# Cortex debug · Tapestry

[Atlas](../../../../navigation/atlas/README.md) / [Connector standard](../../../connector_standard/README.md) / [Programming connectors](../../../connector_standard_programming/README.md) / [Cortex debug](../../README.md)

connector_standard_programming_cortex_debug · example_0062 · f1cf7e

A compact two-by-five debug header. Inspect SWD or JTAG pin assignments and target reference.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0049/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76.2 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CORTEX_DEBUGPTH | 1 → 3.3V, 2 → SWDIO/TMS, 3 → GND, 4 → SWCLK/TCK, 5 → GND, 6 → TDO, 8 → TDI, 9 → GND, 10 → NRESET | Ten contacts and debug signals. Check header orientation | [B75](../../../functional_block_programming_debug_port/example/example_0058/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![Cortex debug on Tapestry](summary.svg)](summary.svg)
<!-- atlas-category:end -->
