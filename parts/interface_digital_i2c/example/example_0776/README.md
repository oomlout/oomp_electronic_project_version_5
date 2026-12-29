<!-- atlas-category:start -->
# I²C · Spark Fun 6 Do F LSM6 DSV16 X

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0776 · be9a0e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_6_do_f_lsm6_dsv16_x_spark_fun_6_do_f_lsm6_dsv16_x_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_6_do_f_lsm6_dsv16_x_spark_fun_6_do_f_lsm6_dsv16_x_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → SDA/PICO, 4 → SCL/SCLK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0156/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → SDA/PICO, 4 → SCL/SCLK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0156/README.md) |
| JP1 | IO | 3 → SCL/SCLK, 4 → SDA/PICO | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0156/README.md) |
| U1 | LSM6DSV16X | P13 → SCL/SCLK, P14 → SDA/PICO | Signal names on the same device | [B4](../../../functional_block_sensor_motion_lsm6dsv16x/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun 6 Do F LSM6 DSV16 X](summary.svg)](summary.svg)
<!-- atlas-category:end -->
