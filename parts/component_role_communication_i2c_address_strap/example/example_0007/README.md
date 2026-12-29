<!-- atlas-category:start -->
# Address strap · Adafruit 24 LC32 I2 C EEPROM

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0007 · 088152

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_24_lc32_pcb_adafruit_24_lc32_i2_c_eeprom_current/README.md) · [Board pattern](../../../board_pattern_storage_eeprom/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_24_lc32_pcb_adafruit_24_lc32_i2_c_eeprom_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ1 | SOLDERJUMPER | 1 → A2, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B5](../../../functional_block_configuration_address/example/example_0001/README.md) |
| SJ2 | SOLDERJUMPER | 1 → A1, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0002/README.md) |
| SJ3 | SOLDERJUMPER | 1 → A0, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0003/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
