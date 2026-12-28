<!-- atlas-category:start -->
# Indicator LED · Thing Plus MGM240 P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0736 · c84430

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_mgm240p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | Yellow | A → Net-(CHG0-Pad2), C → Net-(U4-STAT) | Two-terminal LED in an indicator circuit | [B50](../../../functional_block_indicator_status/example/example_0419/README.md) |
| D4 | BLUE | A → LED/PA08, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0848/README.md) |
| D5 | RED | A → Net-(D5-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0202/README.md) |
| D6 | BLUE | A → DBG_LED_PWR, C → Net-(D6-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0849/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
