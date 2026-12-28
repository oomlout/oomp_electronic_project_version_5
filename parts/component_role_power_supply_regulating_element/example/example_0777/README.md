<!-- atlas-category:start -->
# Regulating element · MG2639 Cellular Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0777 · f40de6

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_mg2639_cellular_shield_mg2639_cellular_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_cellular/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mg2639_cellular_shield_mg2639_cellular_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | SPX29302 | 1 → Net-(U1-ENABLE), 2 → VRAW, 3 → GND, 4 → Net-(U1-VOUT), 5 → ADJUST, 6 → GND | Primary device in power supply/linear regulator | [B4](../../../functional_block_power_supply_linear_regulator/example/example_0121/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
