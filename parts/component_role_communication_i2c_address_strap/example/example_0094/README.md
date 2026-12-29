<!-- atlas-category:start -->
# Address strap · Qwiic Navigation Switch

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0094 · a5b736

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_navigation_switch_qwiic_navigation_switch_current/README.md) · [Board pattern](../../../board_pattern_input_switch/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_navigation_switch_qwiic_navigation_switch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | A0 | 1 → ADR0, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B11](../../../functional_block_configuration_address/example/example_0249/README.md) |
| JP2 | A1 | 1 → ADR1, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B12](../../../functional_block_configuration_address/example/example_0250/README.md) |
| JP3 | A2 | 1 → ADR2, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B13](../../../functional_block_configuration_address/example/example_0251/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
