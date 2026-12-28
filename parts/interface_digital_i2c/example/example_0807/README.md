<!-- atlas-category:start -->
# I²C · Adafruit LTC4316

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0807 · c66af0

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ltc4316_pcb_adafruit_ltc4316_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ltc4316_pcb_adafruit_ltc4316_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA_OUT, 4 → SCL_OUT | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0169/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA_IN, 4 → SCL_IN | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0170/README.md) |
| JP2 | HEADER-1X870MIL | 3 → SCL_IN, 4 → SDA_IN, 5 → SCL_OUT, 6 → SDA_OUT | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0169/README.md) |
| R3 | 10K Pack | 3 → SCL_OUT, 4 → SDA_OUT, 7 → SDA_IN, 8 → SCL_IN | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0258/README.md) |
| X1 | LT4316_DD | 7 → SDA_IN, 8 → SDA_OUT, 9 → SCL_OUT, 10 → SCL_IN | Signal names on the same connector | [B8](../../../functional_block_communication_i2c_address_translator/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit LTC4316](summary.svg)](summary.svg)
<!-- atlas-category:end -->
