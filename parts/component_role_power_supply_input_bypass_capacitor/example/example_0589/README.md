<!-- atlas-category:start -->
# Input bypass capacitor · BreadBoard-Power-Supply_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0589 · 761900

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/README.md) · [Board pattern](../../../board_pattern_power_converter_linear/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 4u7/25V | 1 → GND, 2 → VIN | Recorded association with IC1 at VIN on VIN | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0150/README.md) |
| C3 | 100n | 1 → GND, 2 → VIN | Recorded association with IC1 at VIN on VIN | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0150/README.md) |
| C2 | 4u7/25V | 1 → GND, 2 → VIN | Recorded association with IC2 at VIN on VIN | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0151/README.md) |
| C4 | 100n | 1 → GND, 2 → VIN | Recorded association with IC2 at VIN on VIN | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0151/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
