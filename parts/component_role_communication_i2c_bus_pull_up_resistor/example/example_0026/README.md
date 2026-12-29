<!-- atlas-category:start -->
# I²C bus pull-up resistor · Triple Axis Accelerometer Gyro Breakout MPU 6050

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0026 · 0cc5a5

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_mpu_6050_breakout_triple_axis_accelerometer_gyro_breakout_mpu_6050_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mpu_6050_breakout_triple_axis_accelerometer_gyro_breakout_mpu_6050_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → SCL, 2 → VCC | Direct pull-up to VCC | [B1](../../../functional_block_communication_i2c_pullups/example/example_0142/README.md) |
| R2 | 10k | 1 → SDA, 2 → VCC | Direct pull-up to VCC | [B1](../../../functional_block_communication_i2c_pullups/example/example_0142/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
