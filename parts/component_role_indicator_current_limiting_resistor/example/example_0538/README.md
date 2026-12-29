<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Power Boost Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0538 · a69ce1

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 470 | 1 → Net-(LED1-PadC), 2 → Net-(U3-STAT) | Only LED1 and R1 share Net-(LED1-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0234/README.md) |
| R3 | 1K | 1 → Net-(LED2-PadA), 2 → Net-(U3-STAT) | Only LED2 and R3 share Net-(LED2-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0232/README.md) |
| R5 | 1K | 1 → Net-(LED3-PadC), 2 → GND | Only LED3 and R5 share Net-(LED3-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0231/README.md) |
| R20 | 1K | 1 → Net-(LED4-PadA), 2 → Net-(R20-Pad2) | Only LED4 and R20 share Net-(LED4-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0233/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
