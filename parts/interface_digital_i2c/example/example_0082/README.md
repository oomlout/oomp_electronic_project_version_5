<!-- atlas-category:start -->
# I²C · Adafruit LIS3MDL + LSM6DS33

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0082 · 12d373

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0205/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0205/README.md) |
| IC1 | LIS3MDL | 1 → SCL_3V, 11 → SDA_3V | Signal names on the same device | [B3](../../../functional_block_sensor_motion_magnetometer_lis3mdl/example/example_0001/README.md) |
| IC2 | LSM6DS33 | 2 → SCL_3V, 3 → SDA_3V | Signal names on the same device | [B7](../../../functional_block_sensor_motion_imu_lsm6ds33/example/example_0001/README.md) |
| JP4 | HEADER-1X670MIL | 4 → SCL, 5 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0205/README.md) |
| Q2 | BSS138 | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0052/README.md) |
| R3 | 10K | 5 → SDA_3V, 6 → SDA, 7 → SCL_3V, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0052/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit LIS3MDL + LSM6DS33](summary.svg)](summary.svg)
<!-- atlas-category:end -->
