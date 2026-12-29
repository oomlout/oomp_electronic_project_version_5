<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit CH9328 UART to HID Keyboard Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0787 · db5d71

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → +5V, 2 → GND | Inferred association with IC2 at VCC on +5V | [B7](../../../functional_block_communication_usb_hid_ch9328/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
