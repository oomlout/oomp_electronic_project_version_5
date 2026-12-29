<!-- atlas-category:start -->
# I²C · Adafruit LIS3 MDL + LSM6 DSOX Feather Wing

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0840 · d163ec

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_lsm6_dsox_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_dsox_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_lsm6_dsox_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_dsox_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0106/README.md) |
| IC1 | LIS3MDL | 1 → SCL, 11 → SDA | Signal names on the same device | [B5](../../../functional_block_sensor_motion_lis3mdl/example/example_0005/README.md) |
| JP2 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0106/README.md) |
| JP4 | HEADER-1X4ROUND | 1 → SDA_EX, 2 → SCL_EX | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_1069/README.md) |
| MS1 | FEATHERWING | 17 → SDA, 18 → SCL | Signal names on the same connector | [B10](../../../functional_block_connector_feather/example/example_0025/README.md) |
| U$35 | LSM6DSOX | 2 → SDA_EX, 3 → SCL_EX, 13 → SCL, 14 → SDA | Signal names on the same device | [B6](../../../functional_block_sensor_motion_lsm6dsox/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit LIS3 MDL + LSM6 DSOX Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
