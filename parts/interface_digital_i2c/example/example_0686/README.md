<!-- atlas-category:start -->
# I²C · Adafruit ADXL343 ADT7410 Featherwing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0686 · abc215

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_adxl343_adt7410_featherwing_pcb_adafruit_adxl343_adt7410_featherwing_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0221/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_adxl343_adt7410_featherwing_pcb_adafruit_adxl343_adt7410_featherwing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X1276MIL | 11 → SCL, 12 → SDA | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_0872/README.md) |
| MS1 | FEATHERWING | 17 → SDA, 18 → SCL | Signal names on the same connector | [B15](../../../functional_block_connector_header_feather/example/example_0016/README.md) |
| U1 | ADT7410 | 1 → SCL, 2 → SDA | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_adt7410/example/example_0003/README.md) |
| U2 | ADXL343 | 13 → SDA, 14 → SCL | Signal names on the same device | [B6](../../../functional_block_sensor_motion_adxl343/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ADXL343 ADT7410 Featherwing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
