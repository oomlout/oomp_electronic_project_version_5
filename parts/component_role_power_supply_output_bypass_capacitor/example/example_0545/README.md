<!-- atlas-category:start -->
# Output bypass capacitor · lte cat m1 shield sara r4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0545 · e20525

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 100uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0117/README.md) |
| C7 | 4.7uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0117/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
