<!-- atlas-category:start -->
# I²C · sparkfun 9dof razor imu

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0911 · e43454

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/README.md) · [Board pattern](../../../board_pattern_data_logger_inertial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 31.75 × 31.75 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | I2C_STANDARD | 3 → SDA, 4 → SCL | Signal names on the same connector | [B21](../../../functional_block_connector_header/example/example_1517/README.md) |
| U3 | MPU-9250 | 23 → SCL, 24 → SDA | Signal names on the same device | [B9](../../../functional_block_sensor_motion_mpu9250/example/example_0003/README.md) |
| U4 | ATSAMD21G-A | 31 → SDA, 32 → SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on sparkfun 9dof razor imu](summary.svg)](summary.svg)
<!-- atlas-category:end -->
