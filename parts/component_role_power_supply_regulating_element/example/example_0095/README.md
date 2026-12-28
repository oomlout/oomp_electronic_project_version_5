<!-- atlas-category:start -->
# Regulating element · Spark Fun Music Instrument Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0095 · 1b296c

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_music_instrument_shield_spark_fun_music_instrument_shield_current/README.md) · [Board pattern](../../../board_pattern_audio_shield_midi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_music_instrument_shield_spark_fun_music_instrument_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | 3.3V | 1 → VCC, 2 → GND, 3 → VCC, 4 → Net-(U1-BP), 5 → 3.3V | Primary device in power supply/linear regulator | [B4](../../../functional_block_power_supply_linear_regulator/example/example_0045/README.md) |
| U4 | 1.8V | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → 1.8V | Primary device in power supply/linear regulator | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0044/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
