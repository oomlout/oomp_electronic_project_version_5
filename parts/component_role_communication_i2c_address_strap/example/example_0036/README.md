<!-- atlas-category:start -->
# Address strap · LP55231 breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0036 · 40c0ec

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_lp55231_breakout_lp55231_breakout_current/README.md) · [Board pattern](../../../board_pattern_lighting_led_driver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lp55231_breakout_lp55231_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | A1 | 1 → VCC, 2 → ADDR1, 3 → GND | Address selector candidate. Verify input function and jumper state | [B10](../../../functional_block_configuration_address/example/example_0173/README.md) |
| JP2 | A0 | 1 → VCC, 2 → ADDR0, 3 → GND | Address selector candidate. Verify input function and jumper state | [B9](../../../functional_block_configuration_address/example/example_0172/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
