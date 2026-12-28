<!-- atlas-category:start -->
# Address strap · SparkFun Qwiic 24 Bit ADC - 4 Channel (ADS1219)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0058 · 6b40b5

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | ~ | 1 → A0, 2 → GND | Address selector candidate. Verify input function and jumper state | [B11](../../../functional_block_configuration_address/example/example_0274/README.md) |
| JP5 | ~ | 1 → A0, 2 → +3.3V | Address selector candidate. Verify input function and jumper state | [B12](../../../functional_block_configuration_address/example/example_0275/README.md) |
| JP8 | ~ | 1 → A1, 2 → GND | Address selector candidate. Verify input function and jumper state | [B15](../../../functional_block_configuration_address/example/example_0278/README.md) |
| JP9 | ~ | 1 → A1, 2 → +3.3V | Address selector candidate. Verify input function and jumper state | [B16](../../../functional_block_configuration_address/example/example_0279/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
