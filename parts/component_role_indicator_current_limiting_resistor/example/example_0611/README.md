<!-- atlas-category:start -->
# LED current-limiting resistor · electric imp shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0611 · ba2ca5

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R9 | 330 | 1 → 3.3V, 2 → Net-(LED1-PadA) | Only LED1 and R9 share Net-(LED1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0817/README.md) |
| R8 | 330 | 1 → 3.3V, 2 → Net-(LED2-PadA) | Only LED2 and R8 share Net-(LED2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0818/README.md) |
| R7 | 330 | 1 → 3.3V, 2 → Net-(LED3-PadA) | Only LED3 and R7 share Net-(LED3-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0314/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
