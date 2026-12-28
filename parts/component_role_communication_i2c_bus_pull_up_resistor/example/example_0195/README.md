<!-- atlas-category:start -->
# I²C bus pull-up resistor · SparkFun Qwiic 24 Bit ADC - 4 Channel (ADS1219)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0195 · 6b40b5

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 2.2k | 1 → Net-(JP3-B), 2 → SCL | Optional via JP3 to +3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0348/README.md) |
| R3 | 2.2k | 1 → Net-(JP3-A), 2 → SDA | Optional via JP3 to +3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0348/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
