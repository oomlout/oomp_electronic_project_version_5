<!-- atlas-category:start -->
# Input bypass capacitor · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0563 · f86e88

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | + → 5V, - → GND | Recorded association with U3 at IN on 5V | [B12](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0054/README.md) |
| C4 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U2 at IN on 5V | [B13](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0035/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
