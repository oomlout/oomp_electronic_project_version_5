<!-- atlas-category:start -->
# I²C · Spark Fun LSM9 DS1 Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0968 · f3dc3c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_lsm9_ds1_breakout_spark_fun_lsm9_ds1_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0023/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lsm9_ds1_breakout_spark_fun_lsm9_ds1_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | I2C_STANDARD_NO_SILK | 3 → SDA, 4 → SCL | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_2915/README.md) |
| SJ3 | JUMPER-PAD-3-NC_BY_TRACE | 1 → SDA_PU, 3 → SCL_PU | Signal names on the same device | [B1](../../../functional_block_communication_i2c_pullups/example/example_0332/README.md) |
| U1 | LSM9DS1 | 2 → SCL, 4 → SDA | Signal names on the same device | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun LSM9 DS1 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
