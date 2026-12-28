<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit EZ Link Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0698 · d68dc2

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_classic_pcbs_adafruit_ez_link_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_bluetooth/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_classic_pcbs_adafruit_ez_link_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 470 | 1 → Net-(LED1-PadA), 2 → PAIR_LED | Only LED1 and R2 share Net-(LED1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0299/README.md) |
| R8 | 220 | 1 → Net-(LED3-PadA), 2 → +3V3 | Only LED3 and R8 share Net-(LED3-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0297/README.md) |
| R10 | 220 | 1 → Net-(LED4-PadA), 2 → +3V3 | Only LED4 and R10 share Net-(LED4-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0298/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
