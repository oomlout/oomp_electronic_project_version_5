<!-- atlas-category:start -->
# I²C · Adafruit DAC7578 P Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0501 · 7b2ae1

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dac7578_breakout_pcb_adafruit_dac7578_p_breakout_current/README.md) · [Board pattern](../../../board_pattern_analog_dac/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dac7578_breakout_pcb_adafruit_dac7578_p_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 27.94 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0093/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0093/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0093/README.md) |
| R3 | 4.7K | 3 → SDA, 4 → SCL | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0139/README.md) |
| X1 | DAC7578PW | 15 → SDA, 16 → SCL | Signal names on the same connector | [B1](../../../functional_block_analog_converter_dac7578/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit DAC7578 P Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
