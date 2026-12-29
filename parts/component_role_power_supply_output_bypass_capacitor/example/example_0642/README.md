<!-- atlas-category:start -->
# Output bypass capacitor · BreadBoard-Power-Supply_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0642 · 761900

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/README.md) · [Board pattern](../../../board_pattern_power_converter_linear/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 100n | 1 → GND, 2 → +5V | Recorded association with IC1 at VOUT on +5V | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0150/README.md) |
| C7 | 4u7 | 1 → GND, 2 → +5V | Recorded association with IC1 at VOUT on +5V | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0150/README.md) |
| C5 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC2 at VOUT on +3V3 | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0151/README.md) |
| C8 | 4u7 | 1 → GND, 2 → +3V3 | Recorded association with IC2 at VOUT on +3V3 | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0151/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
