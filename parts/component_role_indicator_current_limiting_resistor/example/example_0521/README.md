<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun TMC6300 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0521 · a13824

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_three_phase_motor_driver_tmc6300_spark_fun_tmc6300_breakout_current/README.md) · [Board pattern](../../../board_pattern_driver_motor/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_three_phase_motor_driver_tmc6300_spark_fun_tmc6300_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1k | 1 → Net-(D1-PadA), 2 → Net-(R3-Pad2) | Only D1 and R3 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0296/README.md) |
| R1 | 2.2k | 1 → GND, 2 → Net-(D3-PadC) | Only D3 and R1 share Net-(D3-PadC) | [B1](../../../functional_block_indicator_activity/example/example_0759/README.md) |
| R14 | 330 | 1 → GND, 2 → Net-(D4-PadC) | Only D4 and R14 share Net-(D4-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0760/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
