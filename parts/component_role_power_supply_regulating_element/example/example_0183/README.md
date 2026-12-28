<!-- atlas-category:start -->
# Regulating element · CC3000 Wi Fi Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0183 · 38c507

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_cc3000_wi_fi_breakout_cc3000_wi_fi_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_wifi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_cc3000_wi_fi_breakout_cc3000_wi_fi_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | LM1117 | 1 → Net-(U1-ADJ), 2 → 3.3V, 3 → VCC, 4 → 3.3V | Primary device in power supply/linear regulator | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0054/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
