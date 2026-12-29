<!-- atlas-category:start -->
# I²C · SparkFun 6DoF IMU Breakout - BMI330 (Qwiic)

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0085 · 130274

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_imu_bmi330_spark_fun_qwiic_imu_bmi330_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_imu_bmi330_spark_fun_qwiic_imu_bmi330_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Qwiic_RA | 3 → SDA/PICO, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0023/README.md) |
| J2 | Qwiic_RA | 3 → SDA/PICO, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0023/README.md) |
| J3 | Conn_01x06 | 3 → SDA/PICO, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0023/README.md) |
| U1 | BMI330 | 13 → SCL, 14 → SDA/PICO | Signal names on the same device | [B4](../../../functional_block_sensor_motion_bmi330/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun 6DoF IMU Breakout - BMI330 (Qwiic)](summary.svg)](summary.svg)
<!-- atlas-category:end -->
