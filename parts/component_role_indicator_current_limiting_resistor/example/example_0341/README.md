<!-- atlas-category:start -->
# LED current-limiting resistor · Interactive Spark Fun Badge

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0341 · 6b1106

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_interactive_badges_interactive_spark_fun_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_interactive_badges_interactive_spark_fun_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → GND, 2 → Net-(D1-PadC) | Only D1 and R2 share Net-(D1-PadC) | [B4](../../../functional_block_indicator_status_power/example/example_0246/README.md) |
| R6 | 330 | 1 → Net-(D2-PadA), 2 → SCK | Only D2 and R6 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0595/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
