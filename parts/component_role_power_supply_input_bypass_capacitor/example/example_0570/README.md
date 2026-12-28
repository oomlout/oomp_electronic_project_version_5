<!-- atlas-category:start -->
# Input bypass capacitor · Micro Mod Ethernet Function Board W5500

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0570 · fa03be

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_function_ethernet_w5500_micro_mod_ethernet_function_board_w5500_current/README.md) · [Board pattern](../../../board_pattern_interface_ethernet/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_function_ethernet_w5500_micro_mod_ethernet_function_board_w5500_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 1.0uF | 1 → 5V, 2 → GND | Recorded association with U4 at IN on 5V | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0156/README.md) |
| C3 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U4 at IN on 5V | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0156/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
