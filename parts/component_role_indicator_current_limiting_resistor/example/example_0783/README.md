<!-- atlas-category:start -->
# LED current-limiting resistor · ESP8266 Thing Dev 4 H

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0783 · f32cdc

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_thing_dev_4_h_esp8266_thing_dev_4_h_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 200 | 1 → Net-(D2-PadC), 2 → Net-(R3-Pad2) | Only D2 and R3 share Net-(D2-PadC) | [B4](../../../functional_block_indicator_status_power/example/example_0350/README.md) |
| R6 | 200 | 1 → GPIO5, 2 → Net-(D3-PadC) | Only D3 and R6 share Net-(D3-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0936/README.md) |
| R15 | 1k | 1 → USBVCC, 2 → Net-(D4-PadA) | Only D4 and R15 share Net-(D4-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0938/README.md) |
| R16 | 1k | 1 → USBVCC, 2 → Net-(D5-PadA) | Only D5 and R16 share Net-(D5-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0937/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
