<!-- atlas-category:start -->
# Input bypass capacitor · Micro Mod ATP Constellation

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0301 · 847aee

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VIN, 2 → GND | Recorded association with U5 at IN on VIN | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0102/README.md) |
| C13 | 0.22uF | 1 → VIN, 2 → GND | Recorded association with U5 at IN on VIN | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0102/README.md) |
| C2 | 10uF | + → VIN, - → GND | Recorded association with U5 at IN on VIN | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0102/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
