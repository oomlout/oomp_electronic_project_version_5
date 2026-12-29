<!-- atlas-category:start -->
# I²C bus pull-up resistor · SparkFun Spectral Sensor - AS7343 (Qwiic)

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0207 · 7024c6

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_spectral_sensor_breakout_as7343_qwiic_spark_fun_as7343_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_spectral/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_spectral_sensor_breakout_as7343_qwiic_spark_fun_as7343_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 2.2k | 1 → SDA, 2 → Net-(JP2-C) | Optional via JP2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0209/README.md) |
| R5 | 2.2k | 1 → Net-(JP2-A), 2 → SCL | Optional via JP2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0209/README.md) |
| R7 | 2.2k | 1 → 1.8V, 2 → SDA_1V8 | Direct pull-up to 1.8V | [B5](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0088/README.md) |
| R8 | 2.2k | 1 → 1.8V, 2 → SCL_1V8 | Direct pull-up to 1.8V | [B4](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0087/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
