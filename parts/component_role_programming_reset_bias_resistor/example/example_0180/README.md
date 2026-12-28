<!-- atlas-category:start -->
# Reset bias resistor · Lily Pad MP3a

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0180 · 7b2a26

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10K | 1 → RST, 2 → 3.3V | Reset connected to 3.3V | [B30](../../../functional_block_analog_rail_bias/example/example_1465/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
