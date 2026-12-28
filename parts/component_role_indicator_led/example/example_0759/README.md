<!-- atlas-category:start -->
# Indicator LED · DA16200 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0759 · d1a3bf

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Yellow | A → Net-(D1-PadA), C → Net-(U3-STAT) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0868/README.md) |
| D3 | RED | A → Net-(D3-PadA), C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0180/README.md) |
| D4 | BLUE | A → STAT_LED, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0867/README.md) |
| LED0 | JUMPER-SMT_2_NC_TRACE_SILK | 1 → Net-(D3-PadA), 2 → 3.3V | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0180/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
