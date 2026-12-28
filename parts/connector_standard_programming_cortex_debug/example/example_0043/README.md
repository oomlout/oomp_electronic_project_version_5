<!-- atlas-category:start -->
# Cortex debug · Artemis Dev Kit

[Atlas](../../../../navigation/atlas/README.md) / [Connector standard](../../../connector_standard/README.md) / [Programming connectors](../../../connector_standard_programming/README.md) / [Cortex debug](../../README.md)

connector_standard_programming_cortex_debug · example_0043 · a081ce

A compact two-by-five debug header. Inspect SWD or JTAG pin assignments and target reference.

[Board overview](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.98 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | CORTEX_JTAG_DEBUG_MINIMUM_PTH | 1 → 3.3V, 2 → TGT_SWDIO, 3 → GND, 4 → TGT_SWCLK, 5 → GND, 6 → TGT_SWO, 9 → GND, 10 → !TGT_RST | Ten contacts and debug signals. Check header orientation | [B40](../../../functional_block_connector_header_swd/example/example_0030/README.md) |
| J3 | CORTEX_JTAG_DEBUG_PTH | 1 → 3.3V, 2 → INTFC_SWDIO, 3 → GND, 4 → INTFC_SWDCLK, 5 → GND, 6 → INTFC_NC6, 8 → INTFC_NC5, 9 → GND, 10 → !INTFC_RST | Ten contacts and debug signals. Check header orientation | [B41](../../../functional_block_connector_header_swd/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![Cortex debug on Artemis Dev Kit](summary.svg)](summary.svg)
<!-- atlas-category:end -->
