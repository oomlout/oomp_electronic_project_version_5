<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun VL6180 Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0082 · 2bef46

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_to_f_range_finder_sensor_vl6180_spark_fun_vl6180_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_distance_time_of_flight/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_to_f_range_finder_sensor_vl6180_spark_fun_vl6180_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 2.2k | 1 → SDA_LV, 2 → 2.8V | Direct pull-up to 2.8V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0080/README.md) |
| R3 | 2.2k | 1 → SCL_LV, 2 → 2.8V | Direct pull-up to 2.8V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0079/README.md) |
| R5 | 2.2k | 1 → SCL, 2 → Net-(R5-Pad2) | Optional via SJ1 to VCC. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0138/README.md) |
| R6 | 2.2k | 1 → SDA, 2 → Net-(R6-Pad2) | Optional via SJ1 to VCC. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0138/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
