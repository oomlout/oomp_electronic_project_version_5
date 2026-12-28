<!-- atlas-category:start -->
# Regulating element · Black Board Artemis

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0497 · 9ea8de

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | LM1117 | 1 → N$15, 2 → 5V, 3 → VIN, 4 → 5V | Primary device in power supply/linear regulator | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0116/README.md) |
| U3 | AP2112-3.3V | 1 → 5V, 2 → GND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112 | [B10](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0052/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
