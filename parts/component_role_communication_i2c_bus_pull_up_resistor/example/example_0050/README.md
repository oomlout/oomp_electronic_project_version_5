<!-- atlas-category:start -->
# I²C bus pull-up resistor · ZX Distance and Gesture Sensor PTH

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0050 · 1b639e

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_zx_distance_and_gesture_sensor_zx_distance_and_gesture_sensor_pth_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_gesture/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_zx_distance_and_gesture_sensor_zx_distance_and_gesture_sensor_pth_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 4.7K | 1 → I2C_SDA, 2 → Net-(R10-Pad2) | Optional via SJ1 to VCC. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0122/README.md) |
| R11 | 4.7K | 1 → I2C_SCL, 2 → Net-(R11-Pad2) | Optional via SJ1 to VCC. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0122/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
