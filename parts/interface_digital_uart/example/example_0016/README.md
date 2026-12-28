<!-- atlas-category:start -->
# UART · SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0016 · 087d07

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| H1 | RedBoard | D0 → IO38/UART0_RX, D1 → IO37/UART0_TX | Signal names on the same connector | [B71](../../../functional_block_connector_header_redboard/example/example_0001/README.md) |
| J13 | Conn_01x06 | 2 → C5_TX, 3 → C5_RX | Signal names on the same connector | [B67](../../../functional_block_connector_header/example/example_1354/README.md) |
| J9 | Conn_01x08 | 1 → IO38/UART0_RX, 2 → IO37/UART0_TX | Signal names on the same connector | [B70](../../../functional_block_connector_header/example/example_1357/README.md) |
| U1 | ESP32-P4 | 69 → IO37/UART0_TX, 70 → IO38/UART0_RX | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_esp32_p4/example/example_0001/README.md) |
| U3 | ESP32-C5-WROOM-1 | 24 → C5_RX, 25 → C5_TX | Signal names on the same device | [B12](../../../functional_block_controller_module_esp32_c5/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)](summary.svg)](summary.svg)
<!-- atlas-category:end -->
