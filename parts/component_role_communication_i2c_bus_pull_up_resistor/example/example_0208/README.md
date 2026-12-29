<!-- atlas-category:start -->
# I²C bus pull-up resistor · ESP32 GPS Motion Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0208 · 713a8d

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 4.7k | 1 → SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B2](../../../functional_block_communication_i2c_pullups/example/example_0210/README.md) |
| R14 | 4.7k | 1 → SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B2](../../../functional_block_communication_i2c_pullups/example/example_0210/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
