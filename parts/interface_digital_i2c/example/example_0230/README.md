<!-- atlas-category:start -->
# I²C · Adafruit ADS7128 8 Channel ADC and GPIO Expander

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0230 · 362da6

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ads7128_8_channel_adc_and_gpio_expander_pcb_adafruit_ads7128_8_channel_adc_and_gpio_expander_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ads7128_8_channel_adc_and_gpio_expander_pcb_adafruit_ads7128_8_channel_adc_and_gpio_expander_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0049/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0049/README.md) |
| JP3 | HEADER-1X870MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0049/README.md) |
| R3 | 10K Pack | 7 → SDA, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0067/README.md) |
| U1 | ADS7128 | 13 → SCL, 14 → SDA | Signal names on the same device | [B3](../../../functional_block_analog_converter_ads7128/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ADS7128 8 Channel ADC and GPIO Expander](summary.svg)](summary.svg)
<!-- atlas-category:end -->
