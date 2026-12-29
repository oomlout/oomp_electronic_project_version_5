<!-- atlas-category:start -->
# I²C · IMU Digital Combo Board 6 Degrees of Freedom ITG3200 ADXL345

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0744 · b6a500

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_imu_digital_combo_board_imu_digital_combo_board_6_degrees_of_freedom_itg3200_adxl345_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_imu_digital_combo_board_imu_digital_combo_board_6_degrees_of_freedom_itg3200_adxl345_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 15.24 × 16.51 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | M06SIP | 3 → SDA, 4 → SCL | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_2555/README.md) |
| U1 | ADXL3451:1 | 13 → SDA, 14 → SCL | Signal names on the same device | [B2](../../../functional_block_sensor_motion_adxl345/example/example_0004/README.md) |
| U3 | ITG-32001:1 | 23 → SCL, 24 → SDA | Signal names on the same device | [B3](../../../functional_block_sensor_motion_itg3200/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on IMU Digital Combo Board 6 Degrees of Freedom ITG3200 ADXL345](summary.svg)](summary.svg)
<!-- atlas-category:end -->
