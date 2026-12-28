<!-- atlas-category:start -->
# Indicator LED · SAMD21 Pro RF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0537 · 94df72

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Green | A → 3.3V, C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0724/README.md) |
| D2 | BLUE | A → STAT_LED, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0722/README.md) |
| D4 | BLUE | A → V_USB, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0723/README.md) |
| D6 | Yellow | A → 3.3V, C → Net-(D6-PadC) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0725/README.md) |
| LED0 | JUMPER-SMT_2_NC_TRACE_SILK | 1 → 3.3V, 2 → Net-(LED0-Pad2) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0278/README.md) |
| LED1 | RED | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0278/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
