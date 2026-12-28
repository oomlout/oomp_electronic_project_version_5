<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Pro Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0511 · 9e3c8c

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 1k | 1 → RXLED, 2 → N$5 | Only D1 and R4 share N$5 | [B7](../../../functional_block_indicator_activity/example/example_0754/README.md) |
| R6 | 1k | 1 → TXLED, 2 → N$7 | Only D3 and R6 share N$7 | [B5](../../../functional_block_indicator_activity/example/example_0753/README.md) |
| R11 | 1k | 1 → N$38, 2 → 3.3V | Only LED1 and R11 share N$38 | [B6](../../../functional_block_indicator_status_power/example/example_0292/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
