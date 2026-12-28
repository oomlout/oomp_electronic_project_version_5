<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit n RF52840 Bluefruit Feather Express

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0745 · e43785

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52840_bluefruit_feather_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52840_bluefruit_feather_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 4.7K | 1 → LED1, 2 → Net-(D2-PadA) | Only D2 and R2 share Net-(D2-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0312/README.md) |
| R3 | 4.7K | 1 → Net-(D3-PadC), 2 → Net-(U3-STAT) | Only D3 and R3 share Net-(D3-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0311/README.md) |
| R5 | 4.7K | 1 → Net-(D4-PadC), 2 → GND | Only D4 and R5 share Net-(D4-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0310/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
