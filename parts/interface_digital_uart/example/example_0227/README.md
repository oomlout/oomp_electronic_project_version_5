<!-- atlas-category:start -->
# UART · Interactive Spark Fun Badge

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0227 · 6b1106

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_interactive_badges_interactive_spark_fun_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_interactive_badges_interactive_spark_fun_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 88.9 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI_BASICPTH | RXI → TXO, TXO → RXI | Signal names on the same connector | [B13](../../../functional_block_connector_uart/example/example_0023/README.md) |
| U1 | ATMEGA328P | 30 → RXI, 31 → TXO | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0025/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Interactive Spark Fun Badge](summary.svg)](summary.svg)
<!-- atlas-category:end -->
