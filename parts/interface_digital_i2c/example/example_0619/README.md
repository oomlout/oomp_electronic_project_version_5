<!-- atlas-category:start -->
# I²C · Adafruit ADS122 C04 24 Bit ADC

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0619 · 993167

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0122/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0122/README.md) |
| IC1 | ADC_ADS122C04RTE | 13 → SDA, 14 → SCL | Signal names on the same device | [B4](../../../functional_block_analog_converter_ads122c04/example/example_0001/README.md) |
| JP2 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0122/README.md) |
| R1 | 10K Pack | 3 → SCL, 4 → SDA | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0183/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ADS122 C04 24 Bit ADC](summary.svg)](summary.svg)
<!-- atlas-category:end -->
