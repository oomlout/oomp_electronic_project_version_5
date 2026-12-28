<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Thing Plus NINA B306

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0179 · 39c3ab

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_nina_b306/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 2.2k | 1 → IO41/LED, 2 → Net-(D2-PadA) | Only D2 and R4 share Net-(D2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0471/README.md) |
| R8 | 1k | 1 → Net-(D4-PadA), 2 → Net-(PWR0-Pad1) | Only D4 and R8 share Net-(D4-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0202/README.md) |
| R9 | 4.7k | 1 → Net-(D5-PadA), 2 → Net-(CHG0-Pad1) | Only D5 and R9 share Net-(D5-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0472/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
