<!-- atlas-category:start -->
# Regulating element · lte cat m1 shield sara r4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0716 · e20525

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2112K-3.3 | 1 → 3.3V, 2 → GND, 3 → GPIO2, 5 → GPS-3.3V | Primary device in power supply/linear regulator/ap2112k | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0144/README.md) |
| U5 | AP7361C-33FGE | 1 → 3.3V, 4 → GND, 5 → VIN, 8 → VIN, EP → GND | Primary device in power supply/linear regulator | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0117/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
