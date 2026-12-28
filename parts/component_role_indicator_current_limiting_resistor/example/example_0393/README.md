<!-- atlas-category:start -->
# LED current-limiting resistor · Lily Pad MP3a

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0393 · 7b2a26

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 330 | 1 → Net-(LED1-PadA), 2 → 3.3V | Only LED1 and R8 share Net-(LED1-PadA) | [B7](../../../functional_block_indicator_status_power/example/example_0261/README.md) |
| R9 | 330 | 1 → STAT, 2 → Net-(LED2-PadC) | Only LED2 and R9 share Net-(LED2-PadC) | [B8](../../../functional_block_indicator_activity/example/example_0643/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
