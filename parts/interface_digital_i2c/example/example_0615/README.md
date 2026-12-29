<!-- atlas-category:start -->
# I²C · Spark Fun IMU Breakout ICM 20948

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0615 · 97405e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_CONNECTORJS-1MM | 3 → SDA/SDI_VIN, 4 → SCL/SCLK_VIN | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0129/README.md) |
| J2 | QWIIC_CONNECTORJS-1MM | 3 → SDA/SDI_VIN, 4 → SCL/SCLK_VIN | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0129/README.md) |
| J3 | CONN_06NO_SILK_NO_POP | 3 → SDA/SDI_VIN, 4 → SCL/SCLK_VIN | Signal names on the same connector | [B12](../../../functional_block_connector_header/example/example_2396/README.md) |
| U2 | 9DoF IMU | 23 → SCL/SCLK, 24 → SDA/SDI | Signal names on the same device | [B1](../../../functional_block_sensor_motion_icm20948/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun IMU Breakout ICM 20948](summary.svg)](summary.svg)
<!-- atlas-category:end -->
