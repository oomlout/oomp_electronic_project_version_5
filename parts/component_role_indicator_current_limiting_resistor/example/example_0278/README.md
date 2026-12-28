<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit EZ Link Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0278 · 595a03

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_ez_link_shield_pcb_adafruit_ez_link_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_ez_link_shield_pcb_adafruit_ez_link_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1K | 1 → N$2, 2 → PAIR_LED | Only LED1 and R2 share N$2 | [B3](../../../functional_block_indicator_activity/example/example_0133/README.md) |
| R8 | 220 | 1 → N$6, 2 → +3V3 | Only LED3 and R8 share N$6 | [B1](../../../functional_block_indicator_activity/example/example_0131/README.md) |
| R10 | 220 | 1 → N$10, 2 → +3V3 | Only LED4 and R10 share N$10 | [B2](../../../functional_block_indicator_activity/example/example_0132/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
