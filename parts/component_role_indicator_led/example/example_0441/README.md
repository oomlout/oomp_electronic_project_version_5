<!-- atlas-category:start -->
# Indicator LED · SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0441 · 7b8ce7

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Red | 1 → GND, 2 → Net-(D1-A) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0328/README.md) |
| D2 | White | 1 → RTK_STAT, 2 → Net-(D2-A) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0648/README.md) |
| D4 | Yellow | 1 → GND, 2 → Net-(D4-A) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0649/README.md) |
| D9 | Blue | 1 → GEO_STAT, 2 → Net-(D9-A) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0647/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
