<!-- atlas-category:start -->
# I²C · ADC Block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0553 · 89d6be

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_edison_adc_block_adc_block_current/README.md) · [Board pattern](../../../board_pattern_data_conversion_adc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_adc_block_adc_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | 41 → GP19_I2C_1_SCL, 43 → GP20_I2C_1_SDA, 45 → GP27_I2C_6_SCL, 47 → GP28_I2C_6_SDA | Signal names on the same connector | [B9](../../../functional_block_connector_host_edison/example/example_0002/README.md) |
| JP3 | EDISON_CONNECTOR_FULLHEADER | 41 → GP19_I2C_1_SCL, 43 → GP20_I2C_1_SDA, 45 → GP27_I2C_6_SCL, 47 → GP28_I2C_6_SDA | Signal names on the same connector | [B8](../../../functional_block_connector_header_edison/example/example_0001/README.md) |
| U1 | ADS1015 | 9 → HV_SDA, 10 → HV_SCL | Signal names on the same device | [B1](../../../functional_block_data_conversion_adc_ads1015/example/example_0001/README.md) |
| U2 | PCA9306 | 5 → HV_SDA, 6 → HV_SCL | Signal names on the same device | [B2](../../../functional_block_level_translation_integrated_pca9306/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on ADC Block](summary.svg)](summary.svg)
<!-- atlas-category:end -->
