<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Li Power Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0154 · 319c6a

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_battery/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 330 | 1 → 5V, 2 → Net-(D1-PadA) | Only D1 and R3 share Net-(D1-PadA) | [B1](../../../functional_block_indicator_status_power/example/example_0193/README.md) |
| R12 | 330 | 1 → Net-(D2-PadC), 2 → STAT | Only D2 and R12 share Net-(D2-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0459/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
