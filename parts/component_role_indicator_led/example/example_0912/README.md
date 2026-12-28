<!-- atlas-category:start -->
# Indicator LED · Spark Fun CAN Bus Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0912 · fbb75d

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_can_bus/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | GREEN | A → LED1, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0961/README.md) |
| D3 | GREEN | A → LED2, C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0962/README.md) |
| D4 | RED | A → 5V, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_status_power/example/example_0367/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
