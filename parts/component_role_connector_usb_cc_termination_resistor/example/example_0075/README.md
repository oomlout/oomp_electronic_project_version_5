<!-- atlas-category:start -->
# USB-C CC termination resistor · Adafruit CH9328 UART to HID Keyboard Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0075 · db5d71

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 5.1K | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B5](../../../functional_block_analog_rail_bias/example/example_0545/README.md) |
| R6 | 5.1K | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B6](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
