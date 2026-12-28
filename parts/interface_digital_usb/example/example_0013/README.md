<!-- atlas-category:start -->
# USB data · SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0013 · 087d07

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | DT1042-04SO | 1 → USB_SERIAL_D-, 3 → USB_SERIAL_D+, 4 → USB_SERIAL_D+, 6 → USB_SERIAL_D- | Signal names on the same device | [B109](../../../functional_block_protection_esd/example/example_0001/README.md) |
| D2 | DT1042-04SO | 1 → USB_OTG_HS_D-, 3 → USB_OTG_HS_D+, 4 → USB_OTG_HS_D+, 6 → USB_OTG_HS_D- | Signal names on the same device | [B110](../../../functional_block_protection_esd/example/example_0002/README.md) |
| J11 | USB_C_Receptacle | A6 → USB_OTG_HS_D+, A7 → USB_OTG_HS_D-, B6 → USB_OTG_HS_D+, B7 → USB_OTG_HS_D- | Signal names on the same connector | [B5](../../../functional_block_connector_usb/example/example_0189/README.md) |
| J2 | USB_C_Receptacle | A6 → USB_SERIAL_D+, A7 → USB_SERIAL_D-, B6 → USB_SERIAL_D+, B7 → USB_SERIAL_D- | Signal names on the same connector | [B4](../../../functional_block_connector_usb/example/example_0188/README.md) |
| U1 | ESP32-P4 | 49 → USB_OTG_HS_D-, 50 → USB_OTG_HS_D+, 52 → USB_SERIAL_D-, 53 → USB_SERIAL_D+ | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_esp32_p4/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)](summary.svg)](summary.svg)
<!-- atlas-category:end -->
