<!-- atlas-category:start -->
# LED current-limiting resistor · Papa Soundie

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0058 · 12f2a8

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R17 | 330 | 1 → Net-(D1-PadA), 2 → SCK | Only D1 and R17 share Net-(D1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0383/README.md) |
| R18 | 2.0k | 1 → GND, 2 → Net-(D2-PadC) | Only D2 and R18 share Net-(D2-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0384/README.md) |
| R26 | 2.0k | 1 → GND, 2 → Net-(D3-PadC) | Only D3 and R26 share Net-(D3-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0385/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
