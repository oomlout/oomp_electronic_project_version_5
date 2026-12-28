<!-- atlas-category:start -->
# UART · Spark Fun ZED F9 R u FL

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0089 · 2b6580

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | CONN_111X11_NO_SILK | 5 → RXI/POCI, 6 → TXO/PICO | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0044/README.md) |
| J7 | CONN_06NO_SILK_NO_POP | 2 → TXO2, 3 → RXI2 | Signal names on the same connector | [B38](../../../functional_block_connector_header/example/example_2605/README.md) |
| R10 | 33 | P7 → RXI2, P8 → TXO2 | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0344/README.md) |
| R9 | 33 | P1 → TXO/PICO, P2 → RXI/POCI | Signal names on the same device | [B6](../../../functional_block_configuration_resistor_network/example/example_0340/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun ZED F9 R u FL](summary.svg)](summary.svg)
<!-- atlas-category:end -->
