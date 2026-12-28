<!-- atlas-category:start -->
# LED current-limiting resistor · DA16200 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0681 · d1a3bf

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1k | 1 → Net-(D1-PadA), 2 → Net-(CHG_LED0-Pad1) | Only D1 and R2 share Net-(D1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0868/README.md) |
| R8 | 1k | 1 → GND, 2 → Net-(D3-PadC) | Only D3 and R8 share Net-(D3-PadC) | [B4](../../../functional_block_indicator_status_power/example/example_0180/README.md) |
| R3 | 1k | 1 → GND, 2 → Net-(D4-PadC) | Only D4 and R3 share Net-(D4-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0867/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
