<!-- atlas-category:start -->
# Address strap · Spark Fun BME280 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0123 · c26c82

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_bme280_breakout_board_spark_fun_bme280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_bme280_breakout_board_spark_fun_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ3 | EN ADR PULLUP | 1 → GND, 2 → SDO/ADR, 3 → Net-(R4-Pad1) | Address selector candidate. Verify input function and jumper state | [B5](../../../functional_block_configuration_address/example/example_0243/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
