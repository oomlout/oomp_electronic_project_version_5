<!-- atlas-category:start -->
# LED current-limiting resistor · P8 X32 A Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0291 · 5c0304

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_p8_x32_a_breakout_p8_x32_a_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_p8_x32_a_breakout_p8_x32_a_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → Net-(LED1-PadA), 2 → 3.3V | Only LED1 and R1 share Net-(LED1-PadA) | [B2](../../../functional_block_indicator_status_power/example/example_0226/README.md) |
| R2 | 330 | 1 → Net-(LED2-PadA), 2 → P15 | Only LED2 and R2 share Net-(LED2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0570/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
