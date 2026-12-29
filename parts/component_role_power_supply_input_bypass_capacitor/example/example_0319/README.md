<!-- atlas-category:start -->
# Input bypass capacitor · Spectacle Button Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0319 · 8e354e

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/README.md) · [Board pattern](../../../board_pattern_input_button/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 2.2uF | 1 → VIN, 2 → GND | Recorded association with U2 at IN on VIN | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0114/README.md) |
| C6 | 0.1uF | 1 → VIN, 2 → GND | Recorded association with U2 at IN on VIN | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0114/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
