<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Music Instrument Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0074 · 1b296c

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_music_instrument_shield_spark_fun_music_instrument_shield_current/README.md) · [Board pattern](../../../board_pattern_audio_shield_midi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_music_instrument_shield_spark_fun_music_instrument_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | A → 1.8V, C → GND | Recorded association with U4 at OUT on 1.8V | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0044/README.md) |
| C2 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U4 at OUT on 1.8V | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0044/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator/example/example_0045/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
