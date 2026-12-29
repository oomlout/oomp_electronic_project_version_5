<!-- atlas-category:start -->
# Address strap · Adafruit GPIO Expander Bonnet

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0095 · a60268

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ADDR0 | SOLDERJUMPER | 1 → A0, 2 → VCCIO | Address selector candidate. Verify input function and jumper state | [B14](../../../functional_block_configuration_address/example/example_0105/README.md) |
| ADDR1 | SOLDERJUMPER | 1 → A1, 2 → VCCIO | Address selector candidate. Verify input function and jumper state | [B15](../../../functional_block_configuration_address/example/example_0106/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
