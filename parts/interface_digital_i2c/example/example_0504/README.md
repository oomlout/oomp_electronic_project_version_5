<!-- atlas-category:start -->
# I²C · Adafruit ISM330 DHCX + LIS3 MDL Feather Wing

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0504 · 7bcdbe

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0094/README.md) |
| IC1 | LIS3MDL | 1 → SCL, 11 → SDA | Signal names on the same device | [B5](../../../functional_block_sensor_motion_lis3mdl/example/example_0004/README.md) |
| JP2 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0094/README.md) |
| JP4 | HEADER-1X4ROUND | 1 → SDA_EX, 2 → SCL_EX | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0616/README.md) |
| MS1 | FEATHERWING | 17 → SDA, 18 → SCL | Signal names on the same connector | [B10](../../../functional_block_connector_feather/example/example_0011/README.md) |
| U$35 | LSM6DSOX | 2 → SDA_EX, 3 → SCL_EX, 13 → SCL, 14 → SDA | Signal names on the same device | [B6](../../../functional_block_sensor_motion_lsm6dsox/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ISM330 DHCX + LIS3 MDL Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
