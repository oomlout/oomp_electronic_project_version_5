<!-- atlas-category:start -->
# I²C · Adafruit FXOS8700 FXAS21002 9 Do F Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0884 · ddf756

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0022/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 27.94 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X670MIL | 2 → SDA, 3 → SCL | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_1117/README.md) |
| U2 | FXOS8700CQ | 4 → SCL_3V, 6 → SDA_3V | Signal names on the same device | [B5](../../../functional_block_sensor_motion_fxos8700/example/example_0001/README.md) |
| U4 | FXAS21002C | 11 → SCL_3V, 12 → SDA_3V | Signal names on the same device | [B4](../../../functional_block_sensor_motion_fxas21002/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit FXOS8700 FXAS21002 9 Do F Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
