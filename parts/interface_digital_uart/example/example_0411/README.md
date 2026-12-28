<!-- atlas-category:start -->
# UART · SparkFun Thing Plus - RA6M5

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0411 · c6430b

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_ra6m5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | THING_PLUS_LOGICAL | 14 → UART_TX/D20, 15 → UART_RX/D21 | Signal names on the same connector | [B45](../../../functional_block_connector_header_thing_plus/example/example_0010/README.md) |
| U1 | R7FA6M5 | 23 → UART_TX/D20, 24 → UART_RX/D21, 65 → TX_RA6/RX_DA14531, 66 → RX_RA6/TX_DA14531 | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_ra6m5/example/example_0001/README.md) |
| U2 | DA14531MOD | 5 → RX_RA6/TX_DA14531, 14 → TX_RA6/RX_DA14531 | Signal names on the same device | [B36](../../../functional_block_communication_bluetooth/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on SparkFun Thing Plus - RA6M5](summary.svg)](summary.svg)
<!-- atlas-category:end -->
