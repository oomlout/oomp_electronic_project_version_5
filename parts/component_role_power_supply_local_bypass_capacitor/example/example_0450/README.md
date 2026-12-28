<!-- atlas-category:start -->
# Local bypass capacitor · Lily Pad MP3a

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0450 · 7b2a26

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C22 | 10uF | A → VBATT_SW, C → GND | Recorded association with U6 at AVDD on VBATT_SW | [B1](../../../functional_block_audio_amplifier_tpa2016d2/example/example_0002/README.md) |
| C23 | 0.1uF | 1 → VBATT_SW, 2 → GND | Recorded association with U6 at AVDD on VBATT_SW | [B1](../../../functional_block_audio_amplifier_tpa2016d2/example/example_0002/README.md) |
| C10 | 4.7uF | 1 → VBATT, 2 → GND | Recorded association with U2 at VBAT on VBATT | [B5](../../../functional_block_battery_charger_mcp73831/example/example_0054/README.md) |
| C3 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at AVCC on 3.3V | [B10](../../../functional_block_controller_microcontroller_atmega328/example/example_0030/README.md) |
| C20 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at AVDD2 on 3.3V | [B41](../../../functional_block_audio_codec_vs1053/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
