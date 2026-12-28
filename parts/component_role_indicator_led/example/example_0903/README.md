<!-- atlas-category:start -->
# Indicator LED · Spark Fun XRP Controller

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0903 · f97338

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Blue | 1 → GND, 2 → Net-(D1-A) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0954/README.md) |
| D2 | Red | 1 → Net-(D2-K), 2 → Net-(D2-A) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_status_power/example/example_0363/README.md) |
| D3 | Red | 1 → Net-(D3-K), 2 → Net-(D3-A) | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_status_power/example/example_0364/README.md) |
| D6 | Red | 1 → POWER_GOOD, 2 → Net-(D6-A) | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_activity/example/example_0955/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
