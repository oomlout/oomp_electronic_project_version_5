<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Bluefruit LE UART Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0126 · 27a5af

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → MODE_LED, 2 → Net-(D1-PadA) | Only D1 and R1 share Net-(D1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0060/README.md) |
| R2 | 1K | 1 → CONNECTED_LED, 2 → Net-(D2-PadA) | Only D2 and R2 share Net-(D2-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0059/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
