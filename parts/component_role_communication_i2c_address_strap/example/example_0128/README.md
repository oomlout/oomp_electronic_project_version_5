<!-- atlas-category:start -->
# Address strap · Spark Fun Mini Moto

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0128 · d5fb5a

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_mini_moto_spark_fun_mini_moto_current/README.md) · [Board pattern](../../../board_pattern_drive_motor/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mini_moto_spark_fun_mini_moto_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | JUMPER-31-2 | 1 → Net-(JP1-Pad1), 2 → A0, 3 → GND | Address selector candidate. Verify input function and jumper state | [B2](../../../functional_block_configuration_address/example/example_0246/README.md) |
| JP2 | JUMPER-31-2 | 1 → Net-(JP1-Pad1), 2 → A1, 3 → GND | Address selector candidate. Verify input function and jumper state | [B2](../../../functional_block_configuration_address/example/example_0246/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
