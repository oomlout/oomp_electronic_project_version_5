<!-- atlas-category:start -->
# Address strap · Qwiic Button

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0025 · 27913e

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_button_qwiic_button_current/README.md) · [Board pattern](../../../board_pattern_input_button_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_button_qwiic_button_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | JUMPER-SMT_2_NO_NO-SILK | 1 → GND, 2 → ADR0 | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0162/README.md) |
| JP4 | JUMPER-SMT_2_NO_NO-SILK | 1 → GND, 2 → ADR1 | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0163/README.md) |
| JP5 | JUMPER-SMT_2_NO_NO-SILK | 1 → GND, 2 → ADR2 | Address selector candidate. Verify input function and jumper state | [B8](../../../functional_block_configuration_address/example/example_0164/README.md) |
| JP7 | JUMPER-SMT_2_NO_NO-SILK | 1 → GND, 2 → ADR3 | Address selector candidate. Verify input function and jumper state | [B9](../../../functional_block_configuration_address/example/example_0165/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
