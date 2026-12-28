<!-- atlas-category:start -->
# I²C · SparkFun Qwiic 24 Bit ADC - 4 Channel (ADS1219)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0430 · 6b40b5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Qwiic_RA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0203/README.md) |
| J2 | Qwiic_RA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0203/README.md) |
| J6 | I2C_01x04 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0203/README.md) |
| U1 | ADS1219IPW | 15 → SDA, 16 → SCL | Signal names on the same device | [B6](../../../functional_block_analog_converter_ads1219/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun Qwiic 24 Bit ADC - 4 Channel (ADS1219)](summary.svg)](summary.svg)
<!-- atlas-category:end -->
