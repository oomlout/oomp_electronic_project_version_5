<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit CH9328 UART to HID Keyboard Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0720 · db5d71

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 22K | 1 → Net-(LED2-PadA), 2 → Net-(IC2-T_LED) | Only LED2 and R2 share Net-(LED2-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0302/README.md) |
| R3 | 22K | 1 → +5V, 2 → Net-(LED3-PadA) | Only LED3 and R3 share Net-(LED3-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0303/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
