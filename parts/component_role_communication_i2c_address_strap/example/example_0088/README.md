<!-- atlas-category:start -->
# Address strap · Adafruit ADS122 C04 24 Bit ADC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0088 · 993167

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/README.md) · [Board pattern](../../../board_pattern_analog_converter_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ads122_c04_24_bit_adc_pcb_adafruit_ads122_c04_24_bit_adc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ1 | SOLDERJUMPER | 1 → VCC, 2 → ADDR0 | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0061/README.md) |
| SJ2 | SOLDERJUMPER | 1 → VCC, 2 → ADDR1 | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0062/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
