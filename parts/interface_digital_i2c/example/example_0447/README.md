<!-- atlas-category:start -->
# I²C · Adafruit VEML7700 STEMMA QT

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0447 · 6fb5e4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_veml7700_pcb_adafruit_veml7700_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ambient_light/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_veml7700_pcb_adafruit_veml7700_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0086/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0086/README.md) |
| IC1 | VEML7700 | 1 → SCL_3V, 4 → SDA_3V | Signal names on the same device | [B6](../../../functional_block_sensor_optical_veml7700/example/example_0001/README.md) |
| JP2 | HEADER-1X5ROUND | 4 → SCL, 5 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0086/README.md) |
| Q2 | BSS138 | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| R3 | 4.7K | 5 → SDA_3V, 6 → SDA, 7 → SCL_3V, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0128/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit VEML7700 STEMMA QT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
