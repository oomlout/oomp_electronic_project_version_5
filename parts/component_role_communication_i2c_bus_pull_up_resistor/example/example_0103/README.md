<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Ambient Light Sensor VEML6030

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0103 · 363d95

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_ambient_sensor_veml6030_spark_fun_ambient_light_sensor_veml6030_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ambient_light/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_ambient_sensor_veml6030_spark_fun_ambient_light_sensor_veml6030_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7k | 1 → SDA, 2 → Net-(JP3-Pad3) | Optional via JP3 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0151/README.md) |
| R2 | 4.7k | 1 → SCL, 2 → Net-(JP3-Pad1) | Optional via JP3 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0151/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
