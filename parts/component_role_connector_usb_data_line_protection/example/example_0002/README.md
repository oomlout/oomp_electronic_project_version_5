<!-- atlas-category:start -->
# USB data-line protection device · SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0002 · 087d07

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | DT1042-04SO | 1 → USB_SERIAL_D-, 2 → GND, 3 → USB_SERIAL_D+, 4 → USB_SERIAL_D+, 5 → 5V_USB1, 6 → USB_SERIAL_D- | Protection device name, data pair and return | [B109](../../../functional_block_protection_esd/example/example_0001/README.md) |
| D2 | DT1042-04SO | 1 → USB_OTG_HS_D-, 2 → GND, 3 → USB_OTG_HS_D+, 4 → USB_OTG_HS_D+, 5 → 5V_USB2, 6 → USB_OTG_HS_D- | Protection device name, data pair and return | [B110](../../../functional_block_protection_esd/example/example_0002/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
