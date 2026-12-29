<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Pressure Sensor BMP581 Qwiic Micro

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0197 · 6baba4

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp581_spark_fun_pressure_sensor_bmp581_qwiic_micro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp581_spark_fun_pressure_sensor_bmp581_qwiic_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2.2k | 1 → SDA, 2 → Net-(JP2-Pad3) | Optional via JP2 to VDD. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0206/README.md) |
| R2 | 2.2k | 1 → Net-(JP2-Pad1), 2 → SCL | Optional via JP2 to VDD. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0206/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
