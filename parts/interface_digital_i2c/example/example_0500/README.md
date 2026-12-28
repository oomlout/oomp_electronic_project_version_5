<!-- atlas-category:start -->
# I²C · Lily Pad MP3a

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0500 · 7b2a26

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | ATMEGA328 | 27 → TRIG2/SDA, 28 → TRIG3/SCL | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_atmega328/example/example_0030/README.md) |
| U6 | TPA2016D2RTJ | 17 → TRIG3/SCL, 19 → TRIG2/SDA | Signal names on the same device | [B1](../../../functional_block_audio_amplifier_tpa2016d2/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Lily Pad MP3a](summary.svg)](summary.svg)
<!-- atlas-category:end -->
