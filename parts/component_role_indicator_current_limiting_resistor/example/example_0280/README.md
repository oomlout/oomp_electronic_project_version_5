<!-- atlas-category:start -->
# LED current-limiting resistor · ft231x breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0280 · 597d60

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_ft231_x_breakout_ft231x_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ft231_x_breakout_ft231x_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 1k | 1 → Net-(R4-Pad1), 2 → Net-(LED1-PadC) | Only LED1 and R4 share Net-(LED1-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0560/README.md) |
| R3 | 1k | 1 → Net-(R3-Pad1), 2 → Net-(LED2-PadC) | Only LED2 and R3 share Net-(LED2-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0561/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
