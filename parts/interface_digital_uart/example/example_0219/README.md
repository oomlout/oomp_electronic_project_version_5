<!-- atlas-category:start -->
# UART · Spark Fun VR IMU Breakout BNO086 QWIIC

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0219 · 686b91

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_vr_imu_breakout_bno086_qwiic_spark_fun_vr_imu_breakout_bno086_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_vr_imu_breakout_bno086_qwiic_spark_fun_vr_imu_breakout_bno086_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_06NO_SILK_FEMALE_PTH | 4 → SCL/SCK/RX, 5 → SDA/MISO/TX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| J2 | SMD | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| J3 | PTH | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| J4 | SMD | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| J6 | SPI | 3 → SCL/SCK/RX, 4 → SDA/MISO/TX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| U2 | BNO086 | 19 → SCL/SCK/RX, 20 → SDA/MISO/TX | Signal names on the same device | [B5](../../../functional_block_sensor_motion_bno086/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun VR IMU Breakout BNO086 QWIIC](summary.svg)](summary.svg)
<!-- atlas-category:end -->
