<!-- atlas-category:start -->
# Output bypass capacitor · Lily Pad MP3a

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0298 · 7b2a26

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 10uF | A → 3.3V, C → GND | Recorded association with U3 at OUT on 3.3V | [B11](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0008/README.md) |
| C7 | 10uF | A → 1.8V, C → GND | Recorded association with U5 at OUT on 1.8V | [B12](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0007/README.md) |
| C8 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U5 at OUT on 1.8V | [B12](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0007/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
