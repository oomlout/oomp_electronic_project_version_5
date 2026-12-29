<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit FT232 H Original

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0198 · 3fe99a

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1K | 1 → +3V3, 2 → Net-(LED1-PadA) | Only LED1 and R3 share Net-(LED1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0092/README.md) |
| R4 | 1K | 1 → +3V3, 2 → Net-(LED2-PadA) | Only LED2 and R4 share Net-(LED2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0093/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
