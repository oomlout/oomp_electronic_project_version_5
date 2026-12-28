<!-- atlas-category:start -->
# Input bypass capacitor · Tiny Reflow Controller

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0262 · 72705e

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/README.md) · [Board pattern](../../../board_pattern_controller_reflow/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 10uF 16V X5R | 1 → 5V0, 2 → GND | Recorded association with U2 at VIN on 5V0 | [B6](../../../functional_block_power_supply_linear_regulator_mcp1700/example/example_0003/README.md) |
| C4 | 100nF | 1 → 5V0, 2 → GND | Recorded association with U2 at VIN on 5V0 | [B6](../../../functional_block_power_supply_linear_regulator_mcp1700/example/example_0003/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
