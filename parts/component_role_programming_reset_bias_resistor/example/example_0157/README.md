<!-- atlas-category:start -->
# Reset bias resistor · SparkFun Qwiic 24 Bit ADC - 4 Channel (ADS1219)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0157 · 6b40b5

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10k | 1 → +3.3V, 2 → ~{RESET} | Reset connected to +3.3V | [B22](../../../functional_block_programming_reset_bias/example/example_0184/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
