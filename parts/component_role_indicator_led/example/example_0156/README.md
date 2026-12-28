<!-- atlas-category:start -->
# Indicator LED · Spark Fun ZED F9 R u FL

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0156 · 2b6580

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D4 | RED | A → 3.3V, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B12](../../../functional_block_indicator_status_power/example/example_0187/README.md) |
| D5 | BLUE | A → PPS, C → Net-(D5-PadC) | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0514/README.md) |
| D6 | BLUE | A → 3.3V, C → Net-(D6-PadC) | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_activity/example/example_0515/README.md) |
| D7 | BLUE | A → GEOF_STAT, C → Net-(D7-PadC) | Two-terminal LED in an indicator circuit | [B11](../../../functional_block_indicator_activity/example/example_0516/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
