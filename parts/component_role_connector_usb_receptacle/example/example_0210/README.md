<!-- atlas-category:start -->
# USB receptacle · SparkFun Thing Plus - ESP32-S3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0210 · bdaea9

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle | S → GND, A5 → Net-(J1-CC1), A6 → ESP20/D+, A7 → ESP19/D-, B5 → Net-(J1-CC2), B6 → ESP20/D+, B7 → ESP19/D-, GND → GND, VBUS → VUSB | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0334/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
