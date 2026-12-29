<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit USB Li Ion Li Poly Charger

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0032 · 0bcb93

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 150 | 1 → Net-(U1-STAT1), 2 → Net-(LED1-PadC) | Only LED1 and R1 share Net-(LED1-PadC) | [B4](../../../functional_block_indicator_status_charge/example/example_0001/README.md) |
| R2 | 150 | 1 → Net-(U1-STAT2), 2 → Net-(LED2-PadC) | Only LED2 and R2 share Net-(LED2-PadC) | [B5](../../../functional_block_indicator_status_charge/example/example_0002/README.md) |
| R3 | 150 | 1 → Net-(LED3-PadC), 2 → Net-(U1-PG) | Only LED3 and R3 share Net-(LED3-PadC) | [B3](../../../functional_block_indicator_status_power_good/example/example_0001/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
