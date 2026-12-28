<!-- atlas-category:start -->
# USB data-line protection device · SparkFun Thing Plus - ESP32-S3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0016 · bdaea9

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | DT1042-04SO | 2 → GND, 4 → ESP19/D-, 5 → VUSB, 6 → ESP20/D+ | Protection device name, data pair and return | [B41](../../../functional_block_protection_esd/example/example_0020/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
