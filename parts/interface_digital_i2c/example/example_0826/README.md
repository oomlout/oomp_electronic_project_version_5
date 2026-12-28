<!-- atlas-category:start -->
# I²C · Adafuit 10 DOF

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0826 · cc8a6e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0272/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X10ROUND | 4 → SCL_5V, 5 → SDA_5V | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_1039/README.md) |
| U1 | L3GD20 | P$2 → SCL_3V, P$3 → SDA_3V | Signal names on the same device | [B5](../../../functional_block_sensor_motion_l3gd20/example/example_0002/README.md) |
| U2 | LSM303DLHC | 2 → SCL_3V, 3 → SDA_3V | Signal names on the same device | [B6](../../../functional_block_sensor_motion_lsm303dlhc/example/example_0003/README.md) |
| U3 | BMP180 | P$5 → SCL_3V, P$6 → SDA_3V | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_bmp180/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafuit 10 DOF](summary.svg)](summary.svg)
<!-- atlas-category:end -->
