<!-- atlas-category:start -->
# LED current-limiting resistor · Danger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0490 · 9831a2

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_danger_shield_danger_shield_current/README.md) · [Board pattern](../../../board_pattern_input_shield/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_danger_shield_danger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | P$1 → GND, P$2 → Net-(LED1-C) | Only LED1 and R1 share Net-(LED1-C) | [B3](../../../functional_block_indicator_status_power/example/example_0287/README.md) |
| R3 | 330 | P$1 → GND, P$2 → Net-(LED2-C) | Only LED2 and R3 share Net-(LED2-C) | [B4](../../../functional_block_indicator_activity/example/example_0729/README.md) |
| R2 | 330 | P$1 → GND, P$2 → Net-(LED3-C) | Only LED3 and R2 share Net-(LED3-C) | [B5](../../../functional_block_indicator_activity/example/example_0730/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
