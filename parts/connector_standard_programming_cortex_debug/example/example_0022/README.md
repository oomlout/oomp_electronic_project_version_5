<!-- atlas-category:start -->
# Cortex debug · tsunami

[Atlas](../../../../navigation/atlas/README.md) / [Connector standard](../../../connector_standard/README.md) / [Programming connectors](../../../connector_standard_programming/README.md) / [Cortex debug](../../README.md)

connector_standard_programming_cortex_debug · example_0022 · 66fd32

A compact two-by-five debug header. Inspect SWD or JTAG pin assignments and target reference.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 74.93 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | CORTEX_DEBUGPTH | 1 → 3.3V, 2 → SWDIO/TMS, 3 → GND, 4 → SWCLK/TCK, 5 → GND, 6 → TDO, 8 → TDI, 9 → GND, 10 → NRESET | Ten contacts and debug signals. Check header orientation | [B107](../../../functional_block_connector_header_swd/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![Cortex debug on tsunami](summary.svg)](summary.svg)
<!-- atlas-category:end -->
