<!-- atlas-category:start -->
# Address strap · Qwiic Current Sensor INA2XX

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0031 · 35ee05

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_current_sensor_ina2_xx_qwiic_current_sensor_ina2xx_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0065/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_current_sensor_ina2_xx_qwiic_current_sensor_ina2xx_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP5 | A0 | 1 → GND, 2 → A0 | Address selector candidate. Verify input function and jumper state | [B10](../../../functional_block_configuration_address/example/example_0167/README.md) |
| JP6 | A1 | 1 → GND, 2 → A1 | Address selector candidate. Verify input function and jumper state | [B11](../../../functional_block_configuration_address/example/example_0168/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
