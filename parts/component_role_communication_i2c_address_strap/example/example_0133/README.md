<!-- atlas-category:start -->
# Address strap · Spark Fun Auto p HAT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0133 · d9aa4c

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | JUMPER-PAD-2 | 1 → GND, 2 → ADD_A0 | Address selector candidate. Verify input function and jumper state | [B72](../../../functional_block_configuration_address/example/example_0252/README.md) |
| JP13 | ADR | 1 → GND, 2 → ADR | Address selector candidate. Verify input function and jumper state | [B69](../../../functional_block_configuration_address/example/example_0200/README.md) |
| JP5 | JUMPER-PAD-2 | 1 → GND, 2 → ADD_A1 | Address selector candidate. Verify input function and jumper state | [B76](../../../functional_block_configuration_address/example/example_0253/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
