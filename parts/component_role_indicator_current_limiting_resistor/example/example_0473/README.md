<!-- atlas-category:start -->
# LED current-limiting resistor · mp3 trigger

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0473 · 92e5f0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0029/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mp3_trigger_mp3_trigger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → Net-(LED1-PadA), 2 → 3.3V | Only LED1 and R1 share Net-(LED1-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0282/README.md) |
| R2 | 330 | 1 → Net-(LED2-PadA), 2 → 3.3V | Only LED2 and R2 share Net-(LED2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0711/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
