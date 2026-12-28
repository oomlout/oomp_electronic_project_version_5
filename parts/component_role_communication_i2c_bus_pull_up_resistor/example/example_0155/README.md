<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit ADS1115 16 Bit I2 C ADC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0155 · 53b2a4

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1115_16_bit_i2_c_adc_current/README.md) · [Board pattern](../../../board_pattern_data_converter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1115_16_bit_i2_c_adc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → VDD, 2 → SCL | Direct pull-up to VDD | [B1](../../../functional_block_communication_i2c_pullups/example/example_0068/README.md) |
| R2 | 10K | 1 → VDD, 2 → SDA | Direct pull-up to VDD | [B1](../../../functional_block_communication_i2c_pullups/example/example_0068/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
