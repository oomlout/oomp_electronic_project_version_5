<!-- atlas-category:start -->
# UART · Spark Fun ZED F9 R Phat

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0415 · c6fe3e

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_phat_zed_f9_r_spark_fun_zed_f9_r_phat_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_phat_zed_f9_r_spark_fun_zed_f9_r_phat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65.0442 × 57.262 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | CONN_06NO_SILK_NO_POP | 4 → RXI2, 5 → TXO2 | Signal names on the same connector | [B36](../../../functional_block_connector_header/example/example_2656/README.md) |
| J6 | RASPBERRYPI-40-PIN-GPIO_SMD_STACK_NOHOLES_NOREF | 8 → RXI/CIPO, 10 → TXO/COPI, 19 → RXI/CIPO, 21 → TXO/COPI, 29 → TX_READY, 8B → RXI/CIPO, 10B → TXO/COPI, 19B → RXI/CIPO, 21B → TXO/COPI, 29B → TX_READY | Signal names on the same connector | [B38](../../../functional_block_connector_header_raspberry_pi/example/example_0018/README.md) |
| R5 | 33 | P1 → TXO/COPI, P2 → RXI/CIPO | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0369/README.md) |
| R6 | 33 | P7 → RXI2, P8 → TXO2 | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0370/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun ZED F9 R Phat](summary.svg)](summary.svg)
<!-- atlas-category:end -->
