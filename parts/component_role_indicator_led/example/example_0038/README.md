<!-- atlas-category:start -->
# Indicator LED · Adafruit USB Li Ion Li Poly Charger

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0038 · 0bcb93

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | STAT1-ORANGE | A → 5.0V, C → Net-(LED1-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_charge/example/example_0001/README.md) |
| LED2 | STAT2-GREEN | A → 5.0V, C → Net-(LED2-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_status_charge/example/example_0002/README.md) |
| LED3 | Power-RED | A → 5.0V, C → Net-(LED3-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power_good/example/example_0001/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
