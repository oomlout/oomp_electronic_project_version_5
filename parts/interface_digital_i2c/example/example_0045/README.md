<!-- atlas-category:start -->
# I²C · Adafruit ADS7830 Breakout PCB

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0045 · 0ad2ba

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ads7830_pcb_adafruit_ads7830_breakout_pcb_current/README.md) · [Board pattern](../../../board_pattern_analog_adc/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ads7830_pcb_adafruit_ads7830_breakout_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0012/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0012/README.md) |
| IC1 | ADC_ADS7830 | 14 → SCL, 15 → SDA | Signal names on the same device | [B1](../../../functional_block_analog_converter_ads7830/example/example_0001/README.md) |
| JP3 | HEADER-1X870MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0012/README.md) |
| R3 | 10K Pack | 7 → SDA, 8 → SCL | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ADS7830 Breakout PCB](summary.svg)](summary.svg)
<!-- atlas-category:end -->
