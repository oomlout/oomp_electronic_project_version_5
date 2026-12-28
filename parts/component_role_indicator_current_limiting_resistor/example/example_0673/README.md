<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Red Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0673 · cdf6ac

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 6.8K | 1 → Net-(D2-PadA), 2 → VCC | Only D2 and R2 share Net-(D2-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0329/README.md) |
| R4 | 2.2k | 1 → Net-(D3-PadA), 2 → SCK | Only D3 and R4 share Net-(D3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0860/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
