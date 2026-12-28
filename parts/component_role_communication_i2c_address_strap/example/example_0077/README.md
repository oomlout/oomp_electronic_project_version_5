<!-- atlas-category:start -->
# Address strap · Adafruit I2 C to 8 Channel Solenoid Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0077 · 8e789c

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_i2_c_to_8_channel_solenoid_driver_pcb_adafruit_i2_c_to_8_channel_solenoid_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_solenoid/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_i2_c_to_8_channel_solenoid_driver_pcb_adafruit_i2_c_to_8_channel_solenoid_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ADDR0 | SOLDERJUMPER | 1 → A0, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B29](../../../functional_block_configuration_address/example/example_0056/README.md) |
| ADDR1 | SOLDERJUMPER | 1 → A1, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B30](../../../functional_block_configuration_address/example/example_0057/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
