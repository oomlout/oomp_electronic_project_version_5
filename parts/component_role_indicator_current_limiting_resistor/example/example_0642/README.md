<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Power Boost 1000 C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0642 · c4fbf5

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/README.md) · [Board pattern](../../../board_pattern_battery_charger_boost/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R20 | 1K | 1 → Net-(LED1-PadA), 2 → Net-(R20-Pad2) | Only LED1 and R20 share Net-(LED1-PadA) | [B4](../../../functional_block_indicator_status_low_battery/example/example_0004/README.md) |
| R5 | 1K | 1 → 5.0V, 2 → Net-(LED2-PadA) | Only LED2 and R5 share Net-(LED2-PadA) | [B10](../../../functional_block_indicator_status_power/example/example_0116/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
