<!-- atlas-category:start -->
# Output bypass capacitor · I2 C Breakout Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0089 · 239f55

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_edison_i2_c_breakout_block_i2_c_breakout_block_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_i2_c_breakout_block_i2_c_breakout_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 10uF | 1 → 3.3V-REGULATED, 2 → GND | Recorded association with U1 at OUT on 3.3V-REGULATED | [B1](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
