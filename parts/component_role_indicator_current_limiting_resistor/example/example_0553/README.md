<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Power Boost 500 C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0553 · ab4e62

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/README.md) · [Board pattern](../../../board_pattern_battery_charger_boost/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 470 | 1 → Net-(LED3-PadC), 2 → Net-(U2-STAT) | Only LED3 and R6 share Net-(LED3-PadC) | [B7](../../../functional_block_indicator_status_charge/example/example_0010/README.md) |
| R7 | 1K | 1 → Net-(LED4-PadA), 2 → Net-(U2-STAT) | Only LED4 and R7 share Net-(LED4-PadA) | [B7](../../../functional_block_indicator_status_charge/example/example_0010/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
