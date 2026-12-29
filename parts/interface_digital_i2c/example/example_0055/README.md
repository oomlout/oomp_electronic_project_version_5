<!-- atlas-category:start -->
# I²C · Triple Axis Accelerometer Gyro Breakout MPU 6050

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0055 · 0cc5a5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_mpu_6050_breakout_triple_axis_accelerometer_gyro_breakout_mpu_6050_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mpu_6050_breakout_triple_axis_accelerometer_gyro_breakout_mpu_6050_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 15.24 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP6 | M10" | 1 → AUX_SDA, 2 → AUX_SCL, 5 → SDA, 6 → SCL | Signal names on the same connector | [B10](../../../functional_block_connector_header/example/example_1390/README.md) |
| U1 | MPU-6050-1 | 6 → AUX_SDA, 7 → AUX_SCL, 23 → SCL, 24 → SDA | Signal names on the same device | [B2](../../../functional_block_sensor_motion_mpu6050/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Triple Axis Accelerometer Gyro Breakout MPU 6050](summary.svg)](summary.svg)
<!-- atlas-category:end -->
