<!-- atlas-category:start -->
# Cortex debug · Spark Fun Main Board Single

[Atlas](../../../../navigation/atlas/README.md) / [Connector standard](../../../connector_standard/README.md) / [Programming connectors](../../../connector_standard_programming/README.md) / [Cortex debug](../../README.md)

connector_standard_programming_cortex_debug · example_0025 · 6fc0aa

A compact two-by-five debug header. Inspect SWD or JTAG pin assignments and target reference.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 86.36 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | CORTEX_JTAG_DEBUG_MINIMUM_PTH | 1 → 3.3V, 2 → SWDIO, 3 → GND, 4 → SWDCK, 5 → GND, 9 → GND, 10 → ~{RESET} | Ten contacts and debug signals. Check header orientation | [B40](../../../functional_block_connector_header_swd/example/example_0016/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![Cortex debug on Spark Fun Main Board Single](summary.svg)](summary.svg)
<!-- atlas-category:end -->
