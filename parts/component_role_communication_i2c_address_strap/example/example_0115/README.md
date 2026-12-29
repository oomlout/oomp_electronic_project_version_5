<!-- atlas-category:start -->
# Address strap · Qwiic GPIO

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0115 · bb13ba

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ADR0 | JUMPER-SMT_2_NC_TRACE_SILK | 1 → ADR0, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B9](../../../functional_block_configuration_address/example/example_0239/README.md) |
| ADR1 | JUMPER-SMT_2_NC_TRACE_SILK | 1 → ADR1, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B10](../../../functional_block_configuration_address/example/example_0240/README.md) |
| ADR2 | JUMPER-SMT_2_NC_TRACE_SILK | 1 → ADR2, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B11](../../../functional_block_configuration_address/example/example_0241/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
