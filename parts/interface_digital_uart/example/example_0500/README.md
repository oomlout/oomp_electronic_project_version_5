<!-- atlas-category:start -->
# UART · Spark Fun Pro Micro RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0500 · f3ec36

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | CONN_12CASTLE | 1 → 9/RX1, 2 → 8/TX1, 11 → 1/RX0, 12 → 0/TX0, 1B → 9/RX1, 2B → 8/TX1, 11B → 1/RX0, 12B → 0/TX0 | Signal names on the same connector | [B18](../../../functional_block_connector_castellated/example/example_0035/README.md) |
| U2 | RP2040 | 2 → 0/TX0, 3 → 1/RX0, 11 → 8/TX1, 12 → 9/RX1 | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Pro Micro RP2040](summary.svg)](summary.svg)
<!-- atlas-category:end -->
