<!-- atlas-category:start -->
# Address strap · Qwiic ADC ADS1219

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0022 · 214b07

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_adc_ads1219_qwiic_adc_ads1219_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_adc_ads1219_qwiic_adc_ads1219_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | G | 1 → A0, 2 → GND | Address selector candidate. Verify input function and jumper state | [B12](../../../functional_block_configuration_address/example/example_0157/README.md) |
| JP5 | V | 1 → A0, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B14](../../../functional_block_configuration_address/example/example_0159/README.md) |
| JP8 | G | 1 → A1, 2 → GND | Address selector candidate. Verify input function and jumper state | [B13](../../../functional_block_configuration_address/example/example_0158/README.md) |
| JP9 | V | 1 → A1, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B15](../../../functional_block_configuration_address/example/example_0160/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
