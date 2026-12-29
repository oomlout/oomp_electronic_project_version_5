<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun d To F TMF8820 Mini

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0005 · 02bdc7

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_d_to_f_imager_tmf882_x_spark_fun_d_to_f_tmf8820_mini_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_distance_time_of_flight/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_d_to_f_imager_tmf882_x_spark_fun_d_to_f_tmf8820_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 2.2k | 1 → SDA, 2 → Net-(I2C0-Pad3) | Optional via I2C0 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0101/README.md) |
| R5 | 2.2k | 1 → SCL, 2 → Net-(I2C0-Pad1) | Optional via I2C0 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0101/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
