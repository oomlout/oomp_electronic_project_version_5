<!-- atlas-category:start -->
# Reset bias resistor · Papa Soundie

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0021 · 12f2a8

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R9 | 10k | 1 → RST, 2 → VCC | Reset connected to VCC | [B4](../../../functional_block_programming_reset/example/example_0109/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
