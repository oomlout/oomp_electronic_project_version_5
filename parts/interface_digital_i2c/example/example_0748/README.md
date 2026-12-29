<!-- atlas-category:start -->
# I²C · Qwiic IMU Bonobo

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0748 · b7dc4d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_imu_bno080_qwiic_imu_bonobo_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_imu_bno080_qwiic_imu_bonobo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_06NO_SILK_FEMALE_PTH | 4 → SCL/SCK/RX, 5 → SDA/MISO/TX | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_2568/README.md) |
| J2 | SMD | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_2570/README.md) |
| J3 | PTH | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B21](../../../functional_block_connector_header/example/example_2569/README.md) |
| J4 | SMD | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_2570/README.md) |
| J6 | SPI | 3 → SCL/SCK/RX, 4 → SDA/MISO/TX | Signal names on the same connector | [B24](../../../functional_block_connector_header/example/example_2571/README.md) |
| SJ1 | JUMPER-SMT_3_2-NC_PASTE_SILK | 1 → SCL_PU, 3 → SDA_PU | Signal names on the same device | [B1](../../../functional_block_communication_i2c_pullups/example/example_0283/README.md) |
| U2 | BNO080 | 15 → S_SCL, 16 → S_SDA, 19 → SCL/SCK/RX, 20 → SDA/MISO/TX | Signal names on the same device | [B4](../../../functional_block_sensor_motion_bno080/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic IMU Bonobo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
