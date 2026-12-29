<!-- atlas-category:start -->
# Regulating element · Breadboard Power Supply

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0833 · 26c918

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_futureshocked_klp4e_breadboard_power_supply_breadboard_power_supply_current/README.md) · [Board pattern](../../../board_pattern_power_converter_linear/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_futureshocked_klp4e_breadboard_power_supply_breadboard_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | LM317_TO-220 | 1 → Net-(U1-ADJ), 2 → /3.3v, 3 → /12V | Primary device in power supply/linear regulator | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0138/README.md) |
| U2 | LM7805_TO220 | 1 → /12V, 2 → GND, 3 → /5V | Primary device in power supply/linear regulator | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0139/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
