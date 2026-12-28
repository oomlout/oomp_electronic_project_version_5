<!-- atlas-category:start -->
# Regulating element · Spark Fun MP3 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0253 · 4eaf0d

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | 3.3V | 1 → VCC, 2 → GND, 3 → VCC, 4 → Net-(U1-BP), 5 → 3.3V | Primary device in power supply/linear regulator/mic520533 | [B6](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0003/README.md) |
| U4 | 1.8V | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → 1.8V | Primary device in power supply/linear regulator/sp6214 | [B7](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0004/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
