<!-- atlas-category:start -->
# LED current-limiting resistor · Thing Plus MGM240 P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0658 · c84430

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_mgm240p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 2.2k | 1 → GND, 2 → Net-(D4-PadC) | Only D4 and R11 share Net-(D4-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0848/README.md) |
| R13 | 1k | 1 → Net-(D5-PadA), 2 → Net-(PWR0-Pad1) | Only D5 and R13 share Net-(D5-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0202/README.md) |
| R15 | 2.2k | 1 → Net-(U3A-PB10), 2 → Net-(D6-PadC) | Only D6 and R15 share Net-(D6-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0849/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
