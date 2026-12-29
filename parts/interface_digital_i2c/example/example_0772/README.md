<!-- atlas-category:start -->
# I²C · Adafruit LSM9 DS0 PCB

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0772 · bd401d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 33.02 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | PowerIO | 5 → SDA_5V, 6 → SCL_5V | Signal names on the same connector | [B16](../../../functional_block_connector_header/example/example_0974/README.md) |
| U1 | LSM9DS0TR | 21 → SCL_3V, 24 → SDA_3V | Signal names on the same device | [B4](../../../functional_block_sensor_motion_lsm9ds0tr/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit LSM9 DS0 PCB](summary.svg)](summary.svg)
<!-- atlas-category:end -->
