<!-- atlas-category:start -->
# I²C · Adafruit ADXL343 ADT7410 Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0233 · 36cce0

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_adxl343_adt7410_sensor_feather_wing_pcb_adafruit_adxl343_adt7410_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_sensor_shield_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_adxl343_adt7410_sensor_feather_wing_pcb_adafruit_adxl343_adt7410_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0050/README.md) |
| JP2 | HEADER-1X1276MIL | 11 → SCL, 12 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0050/README.md) |
| MS1 | FEATHERWING_NODIM | 17 → SDA, 18 → SCL | Signal names on the same connector | [B10](../../../functional_block_connector_feather/example/example_0004/README.md) |
| U1 | ADT7410 | 1 → SCL, 2 → SDA | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_adt7410/example/example_0002/README.md) |
| U2 | ADXL343 | 13 → SDA, 14 → SCL | Signal names on the same device | [B6](../../../functional_block_sensor_motion_adxl343/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ADXL343 ADT7410 Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
