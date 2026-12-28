<!-- atlas-category:start -->
# I²C · Monochron Ratt

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0207 · 31474c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.218 × 70.612 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA168-20P | 27 → SDA, 28 → SCL | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega168/example/example_0002/README.md) |
| IC3 | DS1307 | 5 → SDA, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_clock_realtime_ds1307/example/example_0003/README.md) |
| JP2 | BRK2 | 13 → SDA, 14 → SCL | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_0286/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Monochron Ratt](summary.svg)](summary.svg)
<!-- atlas-category:end -->
