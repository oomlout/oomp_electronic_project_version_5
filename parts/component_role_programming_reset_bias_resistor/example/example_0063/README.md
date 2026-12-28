<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Music Maker MP3 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0063 · 307847

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_music_maker_mp3_shield_pcb_adafruit_music_maker_mp3_shield_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_music_maker_mp3_shield_pcb_adafruit_music_maker_mp3_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R9 | 10K | 1 → RST_5V, 2 → 3.3V | Reset connected to 3.3V | [B27](../../../functional_block_analog_rail_bias/example/example_0149/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
