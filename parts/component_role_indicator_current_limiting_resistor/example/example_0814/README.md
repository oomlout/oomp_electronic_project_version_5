<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit 7in HDMI Backpack

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0814 · fb127e

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_7_hdmi_backpack_pcb_adafruit_7in_hdmi_backpack_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_7_hdmi_backpack_pcb_adafruit_7in_hdmi_backpack_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R14 | 1K | 1 → N$41, 2 → AGND | Only LED1 and R14 share N$41 | [B7](../../../functional_block_indicator_activity/example/example_0182/README.md) |
| R19 | 1K | 1 → N$13, 2 → GND | Only LED2 and R19 share N$13 | [B6](../../../functional_block_indicator_status_power/example/example_0062/README.md) |
| R20 | 1K | 1 → N$45, 2 → N$46 | Only LED3 and R20 share N$45 | [B5](../../../functional_block_indicator_activity/example/example_0181/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
