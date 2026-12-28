<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Mega Pro Mini 3.3 V

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0246 · 4f49e0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_mega_pro_mini_spark_fun_mega_pro_mini_3_3_v_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mega_pro_mini_spark_fun_mega_pro_mini_3_3_v_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → PB7, 2 → Net-(LED1-PadA) | Only LED1 and R1 share Net-(LED1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0532/README.md) |
| R7 | 1k | 1 → 3.3V, 2 → Net-(LED2-PadA) | Only LED2 and R7 share Net-(LED2-PadA) | [B2](../../../functional_block_indicator_status_power/example/example_0215/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
