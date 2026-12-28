<!-- atlas-category:start -->
# I²C · Adafruit NAU7802 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0557 · 8afcd2

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_nau7802_pcb_adafruit_nau7802_breakout_current/README.md) · [Board pattern](../../../board_pattern_analog_adc/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_nau7802_pcb_adafruit_nau7802_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0107/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0107/README.md) |
| IC1 | NAU7802 | 13 → SCL, 14 → SDA | Signal names on the same device | [B1](../../../functional_block_analog_converter_nau7802/example/example_0001/README.md) |
| JP1 | HEADER-1X670MIL | 4 → SCL, 5 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0107/README.md) |
| R3 | 10K | 5 → SCL, 6 → SDA | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0154/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit NAU7802 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
