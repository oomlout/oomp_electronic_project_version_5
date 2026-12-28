<!-- atlas-category:start -->
# LED current-limiting resistor · Pioneer Kit Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0035 · 0cf8dd

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/README.md) · [Board pattern](../../../board_pattern_shield/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → GND, 2 → Net-(LED1-PadC) | Only LED1 and R1 share Net-(LED1-PadC) | [B4](../../../functional_block_indicator_status_power/example/example_0311/README.md) |
| R7 | 1k | 1 → GND, 2 → Net-(LED2-PadC) | Only LED2 and R7 share Net-(LED2-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0370/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
