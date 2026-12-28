<!-- atlas-category:start -->
# Regulating element · Ei Bot Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0203 · 3f9f33

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_ei_bot_board_ei_bot_board_current/README.md) · [Board pattern](../../../board_pattern_driver_stepper/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ei_bot_board_ei_bot_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC4 | LM317MABDT | 1 → N$9, 3 → N$36, 4 → 3.3V | Primary device in power supply/linear regulator | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0057/README.md) |
| IC5 | LM317MABDT | 1 → N$8, 3 → V+, 4 → 5V_ALT | Primary device in power supply/linear regulator | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0058/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
