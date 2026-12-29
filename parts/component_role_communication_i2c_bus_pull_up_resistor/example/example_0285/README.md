<!-- atlas-category:start -->
# I²C bus pull-up resistor · SparkFun Ambient Light Sensor - VEML7700 (Qwiic)

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0285 · 9631b4

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_ambient_light_sensor_veml7700_spark_fun_veml7700_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ambient_light/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_ambient_light_sensor_veml7700_spark_fun_veml7700_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 2.2k | 1 → SCL, 2 → Net-(JP2-A) | Optional via JP2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0247/README.md) |
| R6 | 2.2k | 1 → Net-(JP2-C), 2 → SDA | Optional via JP2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0247/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
