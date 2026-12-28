<!-- atlas-category:start -->
# LED current-limiting resistor · SAMD21 Pro RF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0481 · 94df72

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 1k | 1 → TX_LED, 2 → Net-(D1-PadC) | Only D1 and R7 share Net-(D1-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0724/README.md) |
| R3 | 1k | 1 → GND, 2 → Net-(D2-PadC) | Only D2 and R3 share Net-(D2-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0722/README.md) |
| R9 | 1k | 1 → CHARGE_STAT, 2 → Net-(D4-PadC) | Only D4 and R9 share Net-(D4-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0723/README.md) |
| R10 | 1k | 1 → RX_LED, 2 → Net-(D6-PadC) | Only D6 and R10 share Net-(D6-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0725/README.md) |
| R13 | 1k | 1 → Net-(LED1-PadA), 2 → Net-(LED0-Pad2) | Only LED0 and R13 share Net-(LED0-Pad2) | [B6](../../../functional_block_indicator_status_power/example/example_0278/README.md) |
| R13 | 1k | 1 → Net-(LED1-PadA), 2 → Net-(LED0-Pad2) | Only LED1 and R13 share Net-(LED1-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0278/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
