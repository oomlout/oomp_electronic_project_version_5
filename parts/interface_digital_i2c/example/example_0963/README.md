<!-- atlas-category:start -->
# I²C · Adafruit HTU31 D

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0963 · f0f01d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_htu31_pcb_adafruit_htu31_d_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_humidity/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_htu31_pcb_adafruit_htu31_d_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0194/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0194/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0194/README.md) |
| R5 | 10K | 6 → SDA, 7 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0291/README.md) |
| X1 | HTU31D_ | 1 → SDA, 6 → SCL | Signal names on the same connector | [B3](../../../functional_block_sensor_environmental_htu31/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit HTU31 D](summary.svg)](summary.svg)
<!-- atlas-category:end -->
