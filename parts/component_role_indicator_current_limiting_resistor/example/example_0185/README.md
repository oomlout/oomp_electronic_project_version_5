<!-- atlas-category:start -->
# LED current-limiting resistor · Lilypad Arduino USB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0185 · 3b730e

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_arduino_usb_lilypad_arduino_usb_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wearable/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_arduino_usb_lilypad_arduino_usb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → Net-(LED1-PadA), 2 → 5V | Only LED1 and R1 share Net-(LED1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0480/README.md) |
| R6 | 330 | 1 → Net-(LED2-PadC), 2 → RX_LED | Only LED2 and R6 share Net-(LED2-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0481/README.md) |
| R7 | 330 | 1 → Net-(LED3-PadC), 2 → TX_LED | Only LED3 and R7 share Net-(LED3-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0482/README.md) |
| R8 | 330 | 1 → Net-(LED4-PadA), 2 → USER_LED | Only LED4 and R8 share Net-(LED4-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0483/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
