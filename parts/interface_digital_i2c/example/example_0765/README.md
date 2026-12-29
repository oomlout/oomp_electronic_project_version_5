<!-- atlas-category:start -->
# I²C · Adafruit ICM20948

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0765 · bc601f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0153/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0153/README.md) |
| JP1 | HEADER-1X670MIL | 4 → SCK/SCL, 5 → SDI/SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0153/README.md) |
| JP3 | HEADER-1X670MIL | 4 → AUX_SCL, 5 → AUX_SDA | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0965/README.md) |
| Q3 | BSS138 | 1 → SDI/SDA_1.8V, 3 → SCK/SCL, 4 → SCK/SCL_1.8V, 6 → SDI/SDA | Signal names on the same device | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0043/README.md) |
| R3 | 10K | 1 → SCK/SCL_1.8V, 5 → SDI/SDA_1.8V, 6 → SCK/SCL, 7 → SDI/SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0235/README.md) |
| U$21 | MPU-9250_ICM20948 | 7 → AUX_SCL, 21 → AUX_SDA, 23 → SCK/SCL_1.8V, 24 → SDI/SDA_1.8V | Signal names on the same device | [B7](../../../functional_block_sensor_motion_mpu9250/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ICM20948](summary.svg)](summary.svg)
<!-- atlas-category:end -->
