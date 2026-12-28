<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Winc1500 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0163 · 3449bf

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_winc1500_shield_pcb_adafruit_winc1500_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_wifi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_winc1500_shield_pcb_adafruit_winc1500_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 1K | 1 → GPIO15, 2 → N$6 | Only D1 and R5 share N$6 | [B3](../../../functional_block_indicator_activity/example/example_0072/README.md) |
| R4 | 1K | 1 → GPIO16, 2 → N$5 | Only D2 and R4 share N$5 | [B2](../../../functional_block_indicator_activity/example/example_0071/README.md) |
| R2 | 1K | 1 → N$8, 2 → N$1 | Only D3 and R2 share N$1 | [B1](../../../functional_block_indicator_activity/example/example_0070/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
