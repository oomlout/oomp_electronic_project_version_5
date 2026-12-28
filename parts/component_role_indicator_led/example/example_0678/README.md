<!-- atlas-category:start -->
# Indicator LED · SparkFun Thing Plus - RP2350 (Ding and Dent)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0678 · b96645

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | Red | A → 3.3V, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_status_power/example/example_0313/README.md) |
| D3 | Yellow | A → Net-(D3-PadA), C → Net-(U6-STAT) | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0816/README.md) |
| D4 | Blue | A → WL_GPIO0, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0815/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
