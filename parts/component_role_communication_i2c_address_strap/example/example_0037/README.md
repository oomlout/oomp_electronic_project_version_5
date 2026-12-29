<!-- atlas-category:start -->
# Address strap · Qwiic Mux

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0037 · 40c8f9

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_multiplexer/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | JUMPER-SMT_2_NO_SILK | 1 → ADR2, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B24](../../../functional_block_configuration_address/example/example_0174/README.md) |
| JP2 | JUMPER-SMT_2_NO_SILK | 1 → ADR1, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B25](../../../functional_block_configuration_address/example/example_0267/README.md) |
| JP3 | JUMPER-SMT_2_NO_SILK | 1 → ADR0, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B26](../../../functional_block_configuration_address/example/example_0266/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
