<!-- atlas-category:start -->
# LED current-limiting resistor · Bare Bones Arduino

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0374 · 753580

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_eagle_class_tools_bare_bones_arduino_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_eagle_class_tools_bare_bones_arduino_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | RESISTORPTH-1/4W | P$1 → GND, P$2 → Net-(LED1-C) | Only LED1 and R2 share Net-(LED1-C) | [B2](../../../functional_block_indicator_activity/example/example_0620/README.md) |
| R3 | RESISTORPTH-1/4W | P$1 → GND, P$2 → Net-(LED2-C) | Only LED2 and R3 share Net-(LED2-C) | [B3](../../../functional_block_indicator_activity/example/example_0621/README.md) |
| R4 | RESISTORPTH-1/4W | P$1 → GND, P$2 → Net-(LED3-C) | Only LED3 and R4 share Net-(LED3-C) | [B4](../../../functional_block_indicator_activity/example/example_0622/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
