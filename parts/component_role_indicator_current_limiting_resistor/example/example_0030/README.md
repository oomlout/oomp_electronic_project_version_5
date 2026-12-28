<!-- atlas-category:start -->
# LED current-limiting resistor · USB Boarduino 2.0

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0030 · 0a443d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_boarduino_pcb_usb_boarduino_20_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_boarduino_pcb_usb_boarduino_20_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1.0 K | 1 → Net-(D1-PadA), 2 → VCC | Only D1 and R2 share Net-(D1-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0003/README.md) |
| R3 | 1.0 K | 1 → SCK, 2 → Net-(D2-PadA) | Only D2 and R3 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0011/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
