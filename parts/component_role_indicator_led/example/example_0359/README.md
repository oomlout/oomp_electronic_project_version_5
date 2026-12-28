<!-- atlas-category:start -->
# Indicator LED · Spark Fun STM32 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0359 · 6411bb

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D3 | RED | A → Net-(D3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_status_power/example/example_0239/README.md) |
| D4 | Yellow | A → V_USB, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0584/README.md) |
| D5 | BLUE | A → Net-(D5-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0855/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
