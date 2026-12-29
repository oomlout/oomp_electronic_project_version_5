<!-- atlas-category:start -->
# I²C · Spark Fun IMU Fusion Board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0495 · 7a2636

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20.32 × 27.94 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP8 | M07 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_2152/README.md) |
| U1 | IMU3000 | 23 → SCL, 24 → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_motion_imu3000/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun IMU Fusion Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
