<!-- atlas-category:start -->
# Regulating element · BreadBoard-Power-Supply_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0839 · 761900

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/README.md) · [Board pattern](../../../board_pattern_power_converter_linear/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | VREG-TS1117CW-5V | 1 → GND, 2 → +5V, 3 → VIN, 4 → +5V | Primary device in power supply/linear regulator | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0150/README.md) |
| IC2 | VREG-TS1117CW-3V3 | 1 → GND, 2 → +3V3, 3 → VIN, 4 → +3V3 | Primary device in power supply/linear regulator | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0151/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
