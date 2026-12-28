<!-- atlas-category:start -->
# LED current-limiting resistor · ludus Proto Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0283 · 59dd1b

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current/README.md) · [Board pattern](../../../board_pattern_motor_shield_parallel/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → Net-(LED1-PadA), 2 → AOUT1 | Only LED1 and R1 share Net-(LED1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0567/README.md) |
| R3 | 1K | 1 → Net-(LED2-PadA), 2 → BOUT1 | Only LED2 and R3 share Net-(LED2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0568/README.md) |
| R2 | 1K | 1 → Net-(LED3-PadC), 2 → AOUT1 | Only LED3 and R2 share Net-(LED3-PadC) | [B1](../../../functional_block_indicator_activity/example/example_0564/README.md) |
| R4 | 1K | 1 → Net-(LED4-PadC), 2 → BOUT1 | Only LED4 and R4 share Net-(LED4-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0565/README.md) |
| R5 | 330 | 1 → GND, 2 → Net-(LED5-PadC) | Only LED5 and R5 share Net-(LED5-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0566/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
