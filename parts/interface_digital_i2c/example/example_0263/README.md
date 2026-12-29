<!-- atlas-category:start -->
# I²C · Spark Fun LSM303 C 6 DOF IMU Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0263 · 3f2db9

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_lsm303_c_6_dof_imu_breakout_spark_fun_lsm303_c_6_dof_imu_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_compass/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lsm303_c_6_dof_imu_breakout_spark_fun_lsm303_c_6_dof_imu_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 23.876 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | I2C_STANDARD | 3 → SDA/SDI/SDO, 4 → SCL/SCLK | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_1701/README.md) |
| U1 | LSM303C | 1 → SCL/SCLK, 4 → SDA/SDI/SDO | Signal names on the same device | [B2](../../../functional_block_sensor_motion_lsm303c/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun LSM303 C 6 DOF IMU Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
