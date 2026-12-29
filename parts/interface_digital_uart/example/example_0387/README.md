<!-- atlas-category:start -->
# UART · Qwiic IMU Bonobo

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0387 · b7dc4d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_imu_bno080_qwiic_imu_bonobo_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_imu_bno080_qwiic_imu_bonobo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_06NO_SILK_FEMALE_PTH | 4 → SCL/SCK/RX, 5 → SDA/MISO/TX | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_2568/README.md) |
| J2 | SMD | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_2570/README.md) |
| J3 | PTH | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B21](../../../functional_block_connector_header/example/example_2569/README.md) |
| J4 | SMD | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_2570/README.md) |
| J6 | SPI | 3 → SCL/SCK/RX, 4 → SDA/MISO/TX | Signal names on the same connector | [B24](../../../functional_block_connector_header/example/example_2571/README.md) |
| U2 | BNO080 | 19 → SCL/SCK/RX, 20 → SDA/MISO/TX | Signal names on the same device | [B4](../../../functional_block_sensor_motion_bno080/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Qwiic IMU Bonobo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
