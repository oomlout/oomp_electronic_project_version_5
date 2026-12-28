<!-- atlas-category:start -->
# Regulating element · mp3 trigger

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0458 · 92e5f0

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0029/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | LM1117 | 1 → Net-(U4-ADJ), 2 → 3.3V, 3 → Net-(C5-+) | Primary device in power supply/linear regulator | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0092/README.md) |
| U5 | 1.8V Reg | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → CVDD | Primary device in power supply/linear regulator | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0091/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
