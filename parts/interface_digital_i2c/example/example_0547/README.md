<!-- atlas-category:start -->
# I²C · Adafruit TCA4307

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0547 · 87fa78

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tca4307_pcb_adafruit_tca4307_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_buffer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tca4307_pcb_adafruit_tca4307_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA_IN, 4 → SCL_IN | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0103/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA_OUT, 4 → SCL_OUT | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0104/README.md) |
| IC1 | TCA4307 | 2 → SCL_OUT, 3 → SCL_IN, 6 → SDA_IN, 7 → SDA_OUT | Signal names on the same device | [B5](../../../functional_block_communication_i2c_buffer_tca4307/example/example_0001/README.md) |
| JP2 | HEADER-1X4ROUND | 3 → SCL_OUT, 4 → SDA_OUT | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0104/README.md) |
| JP3 | HEADER-1X670MIL | 3 → SDA_IN, 4 → SCL_IN | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0103/README.md) |
| R1 | 10K | 3 → SDA_IN, 4 → SCL_IN | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0152/README.md) |
| R2 | 10K | 2 → SDA_OUT, 3 → SCL_OUT | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0153/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit TCA4307](summary.svg)](summary.svg)
<!-- atlas-category:end -->
