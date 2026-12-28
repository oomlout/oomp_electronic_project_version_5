<!-- atlas-category:start -->
# USB receptacle · SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0009 · 087d07

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | USB_C_Receptacle | S → Net-(J11-SHIELD), A5 → Net-(J11-CC1), A6 → USB_OTG_HS_D+, A7 → USB_OTG_HS_D-, B5 → Net-(J11-CC2), B6 → USB_OTG_HS_D+, B7 → USB_OTG_HS_D-, GND → GND, VBUS → 5V_USB2 | USB connector candidate with data pair | [B5](../../../functional_block_connector_usb/example/example_0189/README.md) |
| J2 | USB_C_Receptacle | S → Net-(J2-SHIELD), A5 → Net-(J2-CC1), A6 → USB_SERIAL_D+, A7 → USB_SERIAL_D-, B5 → Net-(J2-CC2), B6 → USB_SERIAL_D+, B7 → USB_SERIAL_D-, GND → GND, VBUS → 5V_USB1 | USB connector candidate with data pair | [B4](../../../functional_block_connector_usb/example/example_0188/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
