<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Color Sensor OPT4048 Mini

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0332 · b0346a

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_tristimulus_color_sensor_opt4048_spark_fun_color_sensor_opt4048_mini_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_colour/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_tristimulus_color_sensor_opt4048_spark_fun_color_sensor_opt4048_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2.2k | 1 → SCL, 2 → Net-(I2C_PU0-Pad1) | Optional via I2C_PU0 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0208/README.md) |
| R2 | 2.2k | 1 → SDA, 2 → Net-(I2C_PU0-Pad3) | Optional via I2C_PU0 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0208/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
