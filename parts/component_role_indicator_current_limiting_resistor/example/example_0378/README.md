<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Bluefruit LE USB Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0378 · 764437

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafruit_bluefruit_le_usb_friend_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth_usb/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafruit_bluefruit_le_usb_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → 5.0V, 2 → Net-(LED1-PadA) | Only LED1 and R1 share Net-(LED1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0165/README.md) |
| R2 | 1K | 1 → 5.0V, 2 → Net-(LED2-PadA) | Only LED2 and R2 share Net-(LED2-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0163/README.md) |
| R3 | 1K | 1 → Net-(LED3-PadA), 2 → Net-(U1-P0.18) | Only LED3 and R3 share Net-(LED3-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0164/README.md) |
| R7 | 1K | 1 → Net-(LED4-PadA), 2 → Net-(U1-P0.19) | Only LED4 and R7 share Net-(LED4-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0162/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
