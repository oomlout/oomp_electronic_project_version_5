<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Pro Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0501 · 9b1a52

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 330 | 1 → D14, 2 → Net-(D1-PadC) | Only D1 and R4 share Net-(D1-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0747/README.md) |
| R6 | 330 | 1 → TXLED, 2 → Net-(D3-PadC) | Only D3 and R6 share Net-(D3-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0746/README.md) |
| R11 | 1K | 1 → Net-(LED1-PadA), 2 → VCC | Only LED1 and R11 share Net-(LED1-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0289/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
