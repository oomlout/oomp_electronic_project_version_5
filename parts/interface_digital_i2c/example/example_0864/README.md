<!-- atlas-category:start -->
# I²C · Spark Fun Auto p HAT

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0864 · d9aa4c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65.0508 × 57.0334 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J18 | ISP | 3 → SCL_3.3V, 4 → SDA_3.3V | Signal names on the same connector | [B104](../../../functional_block_programming_test_points/example/example_0003/README.md) |
| J19 | QWIIC_CONNECTORJS-1MM | 3 → SDA_3.3V, 4 → SCL_3.3V | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0172/README.md) |
| J2 | RASPBERRYPI-40-PIN-GPIO_SMD_STACKABLE_NOHOLES | 3 → SDA_3.3V, 5 → SCL_3.3V, 3B → SDA_3.3V, 5B → SCL_3.3V | Signal names on the same connector | [B92](../../../functional_block_connector_header_raspberry_pi/example/example_0019/README.md) |
| U4 | ATTINY84-ARDUINO | 7 → SDA_3.3V, 9 → SCL_3.3V | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_attiny84/example/example_0009/README.md) |
| U6 | CY8C4245LQI-483 | 18 → SCL_OUT, 19 → SDA_OUT, 26 → SCL_3.3V, 27 → SDA_3.3V | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_psoc4/example/example_0001/README.md) |
| U7 | 9DoF IMU | 23 → SCL_1.8V, 24 → SDA_1.8V | Signal names on the same device | [B11](../../../functional_block_sensor_motion_icm20948/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Auto p HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
