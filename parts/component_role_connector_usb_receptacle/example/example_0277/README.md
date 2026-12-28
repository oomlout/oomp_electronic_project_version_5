<!-- atlas-category:start -->
# USB receptacle · Spark Fun Thing Plus ESP32 WROOM C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0277 · feec75

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_2-LAYER_PADS | A5 → Net-(J1-CC1), A6 → D+, A7 → D-, B5 → Net-(J1-CC2), B6 → D+, B7 → D-, GND → GND, GND2 → GND, SHLD1 → Net-(J1-SHLD-PadSHLD1), SHLD2 → Net-(J1-SHLD-PadSHLD1), SHLD3 → Net-(J1-SHLD-PadSHLD1), SHLD4 → Net-(J1-SHLD-PadSHLD1), VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0393/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
