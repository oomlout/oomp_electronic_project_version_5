<!-- atlas-category:start -->
# Indicator LED · Adafruit CH9328 UART to HID Keyboard Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0800 · db5d71

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED2 | RED | A → Net-(LED2-PadA), C → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0302/README.md) |
| LED3 | YELLOW | A → Net-(LED3-PadA), C → Net-(IC2-~{ACT}) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0303/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
