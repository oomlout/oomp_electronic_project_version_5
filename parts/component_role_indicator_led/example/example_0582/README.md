<!-- atlas-category:start -->
# Indicator LED · Spark Fun TMC6300 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0582 · a13824

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_three_phase_motor_driver_tmc6300_spark_fun_tmc6300_breakout_current/README.md) · [Board pattern](../../../board_pattern_driver_motor/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_three_phase_motor_driver_tmc6300_spark_fun_tmc6300_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → Net-(D1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0296/README.md) |
| D3 | BLUE | A → Net-(D3-PadA), C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0759/README.md) |
| D4 | GREEN | A → Net-(D0-Pad1), C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0760/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
