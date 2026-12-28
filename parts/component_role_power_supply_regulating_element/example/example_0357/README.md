<!-- atlas-category:start -->
# Regulating element · Tiny Reflow Controller

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0357 · 72705e

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/README.md) · [Board pattern](../../../board_pattern_controller_reflow/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | MCP1700T-3302E-TT | 1 → GND, 2 → 3V3, 3 → 5V0 | Primary device in power supply/linear regulator/mcp1700 | [B6](../../../functional_block_power_supply_linear_regulator_mcp1700/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
