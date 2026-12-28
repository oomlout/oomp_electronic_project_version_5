<!-- atlas-category:start -->
# UART · Spark Fun Red Stick

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0429 · cdf6ac

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 66.04 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | DNP | 11 → RXI, 12 → TXO | Signal names on the same connector | [B17](../../../functional_block_connector_contact/example/example_0399/README.md) |
| JP8 | DNP | 3 → TXO, 4 → RXI | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_2686/README.md) |
| U2 | ATMEGA328P_TQFP | 30 → RXI, 31 → TXO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atmega328/example/example_0037/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Red Stick](summary.svg)](summary.svg)
<!-- atlas-category:end -->
