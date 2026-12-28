<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Ultimate GPS USB Micro B

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0146 · 300ec9

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_micro_b_current/README.md) · [Board pattern](../../../board_pattern_gnss_usb/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_micro_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 1K | 1 → Net-(D3-PadA), 2 → VDDIO | Only D3 and R4 share Net-(D3-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0067/README.md) |
| R5 | 1K | 1 → Net-(D4-PadA), 2 → VDDIO | Only D4 and R5 share Net-(D4-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0068/README.md) |
| R1 | 1K | 1 → GND, 2 → Net-(LED1-PadC) | Only LED1 and R1 share Net-(LED1-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0125/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
