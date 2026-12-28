<!-- atlas-category:start -->
# Regulating element · Lily Pad MP3a

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0386 · 7b2a26

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | MIC5219 3.3V | 1 → VBATT_SW, 2 → GND, 3 → VBATT_SW, 4 → Net-(U3-BP), 5 → 3.3V | Primary device in power supply/linear regulator/mic5219 | [B11](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0008/README.md) |
| U5 | SP6214 1.8V | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → 1.8V | Primary device in power supply/linear regulator/sp6214 | [B12](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0007/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
