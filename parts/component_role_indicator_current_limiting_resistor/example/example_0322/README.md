<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun STM32 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0322 · 6411bb

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 1k | 1 → Net-(D3-PadA), 2 → Net-(PWR0-Pad1) | Only D3 and R4 share Net-(D3-PadA) | [B7](../../../functional_block_indicator_status_power/example/example_0239/README.md) |
| R5 | 1k | 1 → Net-(U1-STAT), 2 → Net-(D4-PadC) | Only D4 and R5 share Net-(D4-PadC) | [B8](../../../functional_block_indicator_activity/example/example_0584/README.md) |
| R12 | 1k | 1 → Net-(D5-PadA), 2 → D13 | Only D5 and R12 share Net-(D5-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0855/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
