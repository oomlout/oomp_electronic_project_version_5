<!-- atlas-category:start -->
# Address strap · BBB Breakout Cape

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0148 · ee108f

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_beagle_bone_black_proto_cape_bbb_breakout_cape_current/README.md) · [Board pattern](../../../board_pattern_prototype_shield/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_beagle_bone_black_proto_cape_bbb_breakout_cape_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ3 | A1 | 1 → GND, 2 → A1 | Address selector candidate. Verify input function and jumper state | [B9](../../../functional_block_configuration_address/example/example_0263/README.md) |
| SJ4 | A0 | 1 → GND, 2 → A0 | Address selector candidate. Verify input function and jumper state | [B8](../../../functional_block_configuration_address/example/example_0262/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
