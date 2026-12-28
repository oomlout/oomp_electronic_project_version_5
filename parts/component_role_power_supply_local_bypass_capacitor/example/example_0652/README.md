<!-- atlas-category:start -->
# Local bypass capacitor · ISD1932 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0652 · b15875

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_voice_recorder_breakout_isd1932_isd1932_breakout_current/README.md) · [Board pattern](../../../board_pattern_audio_recorder/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_voice_recorder_breakout_isd1932_isd1932_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at VCCA on 5V | [B1](../../../functional_block_audio_player_isd1932/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at VCCA on 5V | [B1](../../../functional_block_audio_player_isd1932/example/example_0001/README.md) |
| C3 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at VCCD on 5V | [B1](../../../functional_block_audio_player_isd1932/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
