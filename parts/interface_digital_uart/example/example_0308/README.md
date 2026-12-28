<!-- atlas-category:start -->
# UART · Spark Fun GPS RTK Surveyor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0308 · 8f7450

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.199 × 110.14 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| BLUETOOTH_BROADCAST0 | SWITCH-DPDT-SMD-AYZ0202 | 2 → ESP_16/BT_RXI, 5 → ESP_17/BT_TXO | Signal names on the same device | [B62](../../../functional_block_input_switch/example/example_0601/README.md) |
| J12 | CONN_041X04_NO_SILK_NO_POP | 2 → EXTERNAL_SERIAL1_RXI/ZED_~{RESET}, 3 → EXTERNAL_SERIAL1_TXO/PPS | Signal names on the same connector | [B53](../../../functional_block_connector_header/example/example_2338/README.md) |
| J2 | CONN_04JST-SMD-LOCKING | 2 → EXTERNAL_SERIAL1_TXO/PPS, 3 → EXTERNAL_SERIAL1_RXI/ZED_~{RESET} | Signal names on the same connector | [B55](../../../functional_block_connector_jst/example/example_0107/README.md) |
| R4 | 33 | P5 → TX2_LV, P6 → RX2_LV | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0355/README.md) |
| SERIAL1_CONNECTION0 | SWITCH-DPDT-SMD-AYZ0202 | 1 → EXTERNAL_SERIAL1_TXO, 4 → EXTERNAL_SERIAL1_RXI | Signal names on the same device | [B63](../../../functional_block_input_switch/example/example_0602/README.md) |
| U1 | ESP-WROOM-3232D-NARROW | 11 → ESP_26/ZED_TX_READY, 27 → ESP_16/BT_RXI, 28 → ESP_17/BT_TXO, 34 → ESP32_RXI, 35 → ESP32_TXO | Signal names on the same device | [B15](../../../functional_block_controller_microcontroller_esp32/example/example_0048/README.md) |
| U3 | U-BLOX_ZED-F9P | 26 → RX2_LV, 27 → TX2_LV, 46 → ESP_26/ZED_TX_READY_LV | Signal names on the same device | [B42](../../../functional_block_communication_gnss/example/example_0016/README.md) |
| U6 | CH340C | 2 → ESP32_RXI, 3 → ESP32_TXO | Signal names on the same device | [B43](../../../functional_block_communication_usb_uart_ch340/example/example_0025/README.md) |
| ZED_CONTROL0 | SWITCH-DPDT-SMD-AYZ0202 | 2 → EXTERNAL_SERIAL1_TXO/PPS, 3 → EXTERNAL_SERIAL1_TXO, 5 → EXTERNAL_SERIAL1_RXI/ZED_~{RESET}, 6 → EXTERNAL_SERIAL1_RXI | Signal names on the same device | [B64](../../../functional_block_input_switch/example/example_0603/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun GPS RTK Surveyor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
