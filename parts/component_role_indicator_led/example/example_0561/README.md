<!-- atlas-category:start -->
# Indicator LED · Spark Fun Pro Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0561 · 9b1a52

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Yellow | A → VCC, C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0747/README.md) |
| D3 | Green | A → VCC, C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0746/README.md) |
| LED1 | Red | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0289/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
