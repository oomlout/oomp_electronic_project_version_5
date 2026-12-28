<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Voice Box Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0181 · 7ba5d9

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_voice_box_shield_spark_fun_voice_box_shield_current/README.md) · [Board pattern](../../../board_pattern_audio_shield_speech/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_voice_box_shield_spark_fun_voice_box_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → RST, 2 → VCC | Reset connected to VCC | [B6](../../../functional_block_analog_rail_bias/example/example_1470/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
