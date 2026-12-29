<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit USB C microlipo charger

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0046 · 10fe82

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_usb_c_microlipo_charger_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_usb_c_microlipo_charger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 470 | 1 → Net-(LED1-PadC), 2 → Net-(U1-STAT) | Only LED1 and R1 share Net-(LED1-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0020/README.md) |
| R2 | 470 | 1 → Net-(LED2-PadA), 2 → Net-(U1-STAT) | Only LED2 and R2 share Net-(LED2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0019/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
