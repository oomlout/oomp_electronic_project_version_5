<!-- atlas-category:start -->
# Regulating element · Red Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0759 · ef4e7d

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0031/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | LM1117 | 1 → N$15, 2 → 5V, 3 → VIN, 4 → 5V | Primary device in power supply/linear regulator/lm1117 | [B1](../../../functional_block_power_supply_linear_regulator_lm1117/example/example_0001/README.md) |
| U2 | MIC5205 | 1 → 5V, 2 → GND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator/mic5205 | [B10](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0018/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
