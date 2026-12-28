<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun MIDI Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0116 · 2528e1

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_midi_shield_spark_fun_midi_shield_current/README.md) · [Board pattern](../../../board_pattern_interface_midi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_midi_shield_spark_fun_midi_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 330 | 1 → VCC, 2 → Net-(LED1-PadA) | Only LED1 and R5 share Net-(LED1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0430/README.md) |
| R6 | 330 | 1 → VCC, 2 → Net-(LED2-PadA) | Only LED2 and R6 share Net-(LED2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0429/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
