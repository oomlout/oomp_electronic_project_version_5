<!-- atlas-category:start -->
# Cortex debug · feather five

[Atlas](../../../../navigation/atlas/README.md) / [Connector standard](../../../connector_standard/README.md) / [Programming connectors](../../../connector_standard_programming/README.md) / [Cortex debug](../../README.md)

connector_standard_programming_cortex_debug · example_0001 · 03505a

A compact two-by-five debug header. Inspect SWD or JTAG pin assignments and target reference.

[Board overview](../../../oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | CONN_02X05 | 1 → +3V3, 2 → /M0_SWDIO, 3 → GND, 4 → /M0_SWCLK, 5 → GND, 6 → Net-(J7-Pad6), 7 → Net-(J7-Pad7), 8 → Net-(J7-Pad8), 9 → Net-(J7-Pad9), 10 → /M0_RST | Ten contacts and debug signals. Check header orientation | [B25](../../../functional_block_connector_header/example/example_0017/README.md) |
| J8 | CONN_02X05 | 1 → +3V3, 2 → /riscJTAG_TMS, 3 → GND, 4 → /riscJTAG_TCK, 5 → GND, 6 → /riscJTAG_TDO, 7 → Net-(J8-Pad7), 8 → /riscJTAG_TDI, 9 → Net-(J8-Pad9), 10 → /riscReset | Ten contacts and debug signals. Check header orientation | [B26](../../../functional_block_connector_header/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![Cortex debug on feather five](summary.svg)](summary.svg)
<!-- atlas-category:end -->
