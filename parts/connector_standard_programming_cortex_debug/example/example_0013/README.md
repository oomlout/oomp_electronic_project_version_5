<!-- atlas-category:start -->
# Cortex debug · Spark Fun Artemis Open Log

[Atlas](../../../../navigation/atlas/README.md) / [Connector standard](../../../connector_standard/README.md) / [Programming connectors](../../../connector_standard_programming/README.md) / [Cortex debug](../../README.md)

connector_standard_programming_cortex_debug · example_0013 · 3b0b72

A compact two-by-five debug header. Inspect SWD or JTAG pin assignments and target reference.

[Board overview](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 30.48 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J14 | CORTEX_JTAG | 1 → 3.3V, 2 → ARTEMIS_SWDIO, 3 → GND, 4 → ARTEMIS_SWDCK, 5 → GND, 6 → SWO, 9 → GND, 10 → ARTEMIS_~{RESET} | Ten contacts and debug signals. Check header orientation | [B57](../../../functional_block_connector_header_swd/example/example_0019/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![Cortex debug on Spark Fun Artemis Open Log](summary.svg)](summary.svg)
<!-- atlas-category:end -->
