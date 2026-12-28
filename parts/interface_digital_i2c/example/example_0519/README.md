<!-- atlas-category:start -->
# I²C · Adafruit INA3221 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0519 · 80cdc7

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ina3221_breakout_pcb_adafruit_ina3221_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_current/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ina3221_breakout_pcb_adafruit_ina3221_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.354 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0098/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0098/README.md) |
| IC1 | INA3221 | 6 → SCL, 7 → SDA | Signal names on the same device | [B7](../../../functional_block_sensor_current_ina3221/example/example_0001/README.md) |
| JP3 | HEADER-1X15 | 3 → SCL, 4 → SDA | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0098/README.md) |
| R6 | 10K pack | 1 → SCL, 2 → SDA | Signal names on the same device | [B6](../../../functional_block_configuration_resistor_network/example/example_0141/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit INA3221 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
