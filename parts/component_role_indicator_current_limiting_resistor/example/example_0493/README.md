<!-- atlas-category:start -->
# LED current-limiting resistor · Papilio Button LED Wing

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0493 · 98fb58

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_papilio_button_led_wing_papilio_button_led_wing_current/README.md) · [Board pattern](../../../board_pattern_input_button/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_papilio_button_led_wing_papilio_button_led_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 220 | 1 → Net-(LED1-PadA), 2 → LED1 | Only LED1 and R1 share Net-(LED1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0733/README.md) |
| R2 | 220 | 1 → Net-(LED2-PadA), 2 → LED2 | Only LED2 and R2 share Net-(LED2-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0734/README.md) |
| R3 | 220 | 1 → Net-(LED3-PadA), 2 → LED3 | Only LED3 and R3 share Net-(LED3-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0732/README.md) |
| R4 | 220 | 1 → Net-(LED4-PadA), 2 → LED4 | Only LED4 and R4 share Net-(LED4-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0731/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
