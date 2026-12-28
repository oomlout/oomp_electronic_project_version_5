<!-- atlas-category:start -->
# LED current-limiting resistor · UBW32 MX460

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0273 · 5877c0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_pic32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 330 | 1 → Net-(LED1-PadA), 2 → 3.3V | Only LED1 and R7 share Net-(LED1-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0558/README.md) |
| R6 | 330 | 1 → Net-(LED2-PadA), 2 → 3.3V | Only LED2 and R6 share Net-(LED2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0557/README.md) |
| R4 | 330 | 1 → Net-(LED3-PadA), 2 → 3.3V | Only LED3 and R4 share Net-(LED3-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0559/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
