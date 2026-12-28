<!-- atlas-category:start -->
# Regulating element · Red Board Edge

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0399 · 80114c

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | MIC5205-3.3V | 1 → 5V, 2 → GND, 3 → 5V, 4 → Net-(U2-Pad4), 5 → 3.3V | Primary device in power supply/linear regulator | [B58](../../../functional_block_power_supply_linear_regulator/example/example_0084/README.md) |
| U6 | LM1117 | 1 → Net-(R14-Pad2), 2 → 5V, 3 → VIN, 4 → 5V | Primary device in power supply/linear regulator | [B62](../../../functional_block_power_supply_linear_regulator/example/example_0085/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
