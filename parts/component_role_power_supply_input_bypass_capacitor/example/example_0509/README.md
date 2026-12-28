<!-- atlas-category:start -->
# Input bypass capacitor · lte cat m1 shield sara r4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0509 · e20525

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 4.7uF | 1 → VIN, 2 → GND | Recorded association with U5 at IN on VIN | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0117/README.md) |
| C1 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at IN on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0144/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
