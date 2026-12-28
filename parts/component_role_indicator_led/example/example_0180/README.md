<!-- atlas-category:start -->
# Indicator LED · Spark Fun Li Power Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0180 · 319c6a

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_battery/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → Net-(D1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_status_power/example/example_0193/README.md) |
| D2 | RED | A → VBUS, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0459/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
