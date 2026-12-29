<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun APDS 9960 RGB and Gesture Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0218 · 748e43

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_apds_9960_rgb_and_gesture_sensor_hardware_spark_fun_apds_9960_rgb_and_gesture_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_gesture/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_apds_9960_rgb_and_gesture_sensor_hardware_spark_fun_apds_9960_rgb_and_gesture_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 4.7k | 1 → SDA, 2 → Net-(R2-Pad2) | Optional via SJ1 to VCC. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0215/README.md) |
| R3 | 4.7k | 1 → SCL, 2 → Net-(R3-Pad2) | Optional via SJ1 to VCC. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0215/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
