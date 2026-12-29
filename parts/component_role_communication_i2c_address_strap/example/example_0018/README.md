<!-- atlas-category:start -->
# Address strap · Adafruit PCF8575

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0018 · 1c4eea

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pcf8575_pcb_adafruit_pcf8575_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pcf8575_pcb_adafruit_pcf8575_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ADDR0 | SOLDERJUMPER | 1 → A0, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0115/README.md) |
| ADDR1 | SOLDERJUMPER | 1 → A1, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0116/README.md) |
| ADDR2 | SOLDERJUMPER | 1 → A2, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B5](../../../functional_block_configuration_address/example/example_0028/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
