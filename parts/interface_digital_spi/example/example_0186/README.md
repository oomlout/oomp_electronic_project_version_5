<!-- atlas-category:start -->
# SPI · Spark Fun VR IMU Breakout BNO086 QWIIC

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0186 · 686b91

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_vr_imu_breakout_bno086_qwiic_spark_fun_vr_imu_breakout_bno086_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_vr_imu_breakout_bno086_qwiic_spark_fun_vr_imu_breakout_bno086_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_06NO_SILK_FEMALE_PTH | 4 → SCL/SCK/RX, 5 → SDA/MISO/TX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| J2 | SMD | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| J3 | PTH | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| J4 | SMD | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| J6 | SPI | 3 → SCL/SCK/RX, 4 → SDA/MISO/TX, 5 → ADDR/MOSI | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0096/README.md) |
| U2 | BNO086 | 17 → ADDR/MOSI, 19 → SCL/SCK/RX, 20 → SDA/MISO/TX | Signal names on the same device | [B5](../../../functional_block_sensor_motion_bno086/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun VR IMU Breakout BNO086 QWIIC](summary.svg)](summary.svg)
<!-- atlas-category:end -->
