<!-- atlas-category:start -->
# I²C · Adafruit TIMESQUARE

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0360 · 573d45

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_timesquare_diy_watch_kit_adafruit_timesquare_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_matrix/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_timesquare_diy_watch_kit_adafruit_timesquare_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.688 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | DS1337 | 5 → I2C_SDA, 6 → I2C_SCL | Signal names on the same device | [B1](../../../functional_block_clock_realtime_ds1337/example/example_0001/README.md) |
| IC2 | ATMEGA168PROUND | 27 → I2C_SDA, 28 → I2C_SCL | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega168/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit TIMESQUARE](summary.svg)](summary.svg)
<!-- atlas-category:end -->
