<!-- atlas-category:start -->
# I²C · ADXL345 STEMMA QT

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0428 · 6afc22

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The rectangle shows the measured bounds only.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA/SDIO, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0205/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA/SDIO, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0205/README.md) |
| JP1 | 1X06_ROUND_70 | 4 → SCL, 5 → SDA/SDIO | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0205/README.md) |
| Q2 | BSS138 | 1 → SCL_3V, 3 → SDA/SDIO, 4 → SDA/SDIO_3V, 6 → SCL | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0052/README.md) |
| R3 | 10K | 5 → SDA/SDIO_3V, 6 → SDA/SDIO, 7 → SCL_3V, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0052/README.md) |
| U1 | ADXL343 | 13 → SDA/SDIO_3V, 14 → SCL_3V | Signal names on the same device | [B3](../../../functional_block_sensor_motion_accelerometer_adxl343/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on ADXL345 STEMMA QT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
