<!-- atlas-category:start -->
# Output bypass capacitor · OSHCamp 2023 Badge

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0073 · 1a3356

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 47u | 1 → VCC, 2 → GND | Recorded association with IC2 at VOUT on VCC | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0032/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
