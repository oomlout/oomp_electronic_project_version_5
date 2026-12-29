<!-- atlas-category:start -->
# I²C · LSM303 breakout board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0600 · 94bd53

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_compass/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20.32 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | M04PTH | 1 → SCL, 2 → SDA | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_2371/README.md) |
| U1 | LSM303DLHSMD | 19 → SDA_M, 20 → SCL_M, 24 → SCL_M, 25 → SDA_M | Signal names on the same device | [B1](../../../functional_block_sensor_motion_lsm303dlh/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on LSM303 breakout board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
