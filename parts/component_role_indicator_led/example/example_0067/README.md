<!-- atlas-category:start -->
# Indicator LED · Papa Soundie

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0067 · 12f2a8

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | GREEN | A → Net-(D1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0383/README.md) |
| D2 | RED | A → Net-(U2-NFDIO5/IO0_5), C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0384/README.md) |
| D3 | RED | A → Net-(U1-PC2(ADC2)), C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0385/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
