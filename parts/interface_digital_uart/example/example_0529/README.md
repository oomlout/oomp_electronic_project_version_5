<!-- atlas-category:start -->
# UART · Spark Fun RTK Express Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0529 · fd6c1b

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.199 × 110.14 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 33 | P1 → TX2_LV, P2 → RX2_LV | Signal names on the same device | [B7](../../../functional_block_configuration_resistor_network/example/example_0383/README.md) |
| U11 | U-BLOX_ZED_F9R | P26 → RX2_LV, P27 → TX2_LV, P46 → ESP_26/ZED_TX_READY_LV | Signal names on the same device | [B53](../../../functional_block_communication_gnss/example/example_0030/README.md) |
| U5 | ESP-WROOM-3232D | 6 → ESP_I34/ZED_TX_READY, 34 → ESP32_RXI, 35 → ESP32_TXO | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0056/README.md) |
| U6 | CH340C | 2 → ESP32_RXI, 3 → ESP32_TXO | Signal names on the same device | [B54](../../../functional_block_communication_usb_uart_ch340/example/example_0025/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun RTK Express Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
