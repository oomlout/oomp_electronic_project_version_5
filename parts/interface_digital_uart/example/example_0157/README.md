<!-- atlas-category:start -->
# UART · Spark Fun GNSS Timing ZED F9 T

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0157 · 4afdf5

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Radio | 2 → TXO2, 3 → RXI2 | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_1789/README.md) |
| J7 | CONN_09NO_SILK | 2 → TXO/CIPO, 3 → RXI/COPI, 5 → RXI2, 6 → TXO2 | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0078/README.md) |
| R2 | 33 | P3 → RX1_LV, P4 → TX1_LV, P5 → TXO/CIPO, P6 → RXI/COPI | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0348/README.md) |
| R4 | 33 | P1 → TX2_LV, P2 → RX2_LV, P7 → RXI2, P8 → TXO2 | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0349/README.md) |
| U3 | U-BLOX_ZED_F9T | 26 → RX2_LV, 27 → TX2_LV, 42 → TX1_LV, 43 → RX1_LV, 46 → TX_READY_LV | Signal names on the same device | [B22](../../../functional_block_communication_gnss/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun GNSS Timing ZED F9 T](summary.svg)](summary.svg)
<!-- atlas-category:end -->
