<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Bluefruit EZ Key

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0005 · 021764

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_ez_key_pcb_adafruit_bluefruit_ez_key_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_ez_key_pcb_adafruit_bluefruit_ez_key_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1K | 1 → Net-(LED1-PadA), 2 → ACT_LED | Only LED1 and R2 share Net-(LED1-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0003/README.md) |
| R3 | 1K | 1 → Net-(LED2-PadC), 2 → GND | Only LED2 and R3 share Net-(LED2-PadC) | [B1](../../../functional_block_indicator_activity/example/example_0002/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
