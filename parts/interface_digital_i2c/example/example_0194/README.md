<!-- atlas-category:start -->
# I²C · DS1307 Rev B

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0194 · 2ca178

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_ds1307_breakout_board_ds1307_rev_b_current/README.md) · [Board pattern](../../../board_pattern_clock_realtime_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ds1307_breakout_board_ds1307_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 21.59 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X576MIL | 2 → SCL, 3 → SDA | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_0240/README.md) |
| U1 | DS1307 | 5 → SDA, 6 → SCL | Signal names on the same device | [B2](../../../functional_block_clock_realtime_ds1307/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on DS1307 Rev B](summary.svg)](summary.svg)
<!-- atlas-category:end -->
