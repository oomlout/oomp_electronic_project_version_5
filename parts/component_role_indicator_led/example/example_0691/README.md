<!-- atlas-category:start -->
# Indicator LED · Spark Fun GPS ZED F9 K

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0691 · bd1177

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_dead_reckoning_zed_f9_k_spark_fun_gps_zed_f9_k_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_dead_reckoning_zed_f9_k_spark_fun_gps_zed_f9_k_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D4 | RED | A → 3.3V, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B12](../../../functional_block_indicator_status_power/example/example_0315/README.md) |
| D5 | BLUE | A → PPS, C → Net-(D5-PadC) | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0820/README.md) |
| D6 | BLUE | A → RTK_STAT, C → Net-(D6-PadC) | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_activity/example/example_0821/README.md) |
| D7 | BLUE | A → GEOF_STAT, C → Net-(D7-PadC) | Two-terminal LED in an indicator circuit | [B11](../../../functional_block_indicator_activity/example/example_0822/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
