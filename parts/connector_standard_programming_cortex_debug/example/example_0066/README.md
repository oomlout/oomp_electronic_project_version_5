<!-- atlas-category:start -->
# Cortex debug · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Connector standard](../../../connector_standard/README.md) / [Programming connectors](../../../connector_standard_programming/README.md) / [Cortex debug](../../README.md)

connector_standard_programming_cortex_debug · example_0066 · f86e88

A compact two-by-five debug header. Inspect SWD or JTAG pin assignments and target reference.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | CORTEX_JTAG_DEBUG_PTH_NS | 1 → 3.3V, 2 → TMS, 3 → GND, 4 → TCK, 5 → GND, 6 → TDO, 8 → TDI, 9 → GND, 10 → !RESET | Ten contacts and debug signals. Check header orientation | [B30](../../../functional_block_connector_header/example/example_2967/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![Cortex debug on Red Five](summary.svg)](summary.svg)
<!-- atlas-category:end -->
