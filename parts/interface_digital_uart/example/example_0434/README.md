<!-- atlas-category:start -->
# UART · Spark Fun RTK Facet L Band Main

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0434 · d0f9d9

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.5 × 43 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J10 | FPC_12_0.5MM_BACKFLIP | 10 → ESP_33/RADIO_RXI, 11 → ESP_32/RADIO_TXO | Signal names on the same connector | [B90](../../../functional_block_connector_flex/example/example_0028/README.md) |
| J18 | FPC_12_0.5MM_BACKFLIP | 1 → EXTERNAL_SERIAL1_RXI, 2 → EXTERNAL_SERIAL1_TXO, 9 → ZED_RXI2, 10 → ZED_TXO2 | Signal names on the same connector | [B92](../../../functional_block_connector_flex/example/example_0030/README.md) |
| U1 | 74HC4052D | 1 → ESP_17/ZED_RXI1, 3 → EXTERNAL_SERIAL1_RXI, 12 → ESP_16/ZED_TXO1, 13 → EXTERNAL_SERIAL1_TXO | Signal names on the same device | [B34](../../../functional_block_analog_multiplexer/example/example_0010/README.md) |
| U3 | U-BLOX_ZED-F9P | 26 → RX2_LV, 27 → TX2_LV | Signal names on the same device | [B80](../../../functional_block_communication_gnss/example/example_0023/README.md) |
| U5 | ESP-WROOM-3232D-DFMP | 8 → ESP_32/RADIO_TXO, 9 → ESP_33/RADIO_RXI, 27 → ESP_16/ZED_TXO1, 28 → ESP_17/ZED_RXI1, 34 → ESP32_RXI, 35 → ESP32_TXO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0054/README.md) |
| U6 | CH340C | 2 → ESP32_RXI, 3 → ESP32_TXO | Signal names on the same device | [B83](../../../functional_block_communication_usb_uart_ch340/example/example_0028/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun RTK Facet L Band Main](summary.svg)](summary.svg)
<!-- atlas-category:end -->
