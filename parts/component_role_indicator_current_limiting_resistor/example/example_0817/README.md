<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun Timing GNSS Breakout - mosaic-T

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0817 · fbd999

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_t_spark_fun_gnss_mosaic_t_current/README.md) · [Board pattern](../../../board_pattern_gnss_timing/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_t_spark_fun_gnss_mosaic_t_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 4.7k | 1 → Net-(D2-A), 2 → Net-(PWR1-A) | Only D2 and R6 share Net-(D2-A) | [B5](../../../functional_block_indicator_status_power/example/example_0328/README.md) |
| R7 | 2.2k | 1 → Net-(D3-A), 2 → Net-(PVT1-A) | Only D3 and R7 share Net-(D3-A) | [B3](../../../functional_block_indicator_activity/example/example_0963/README.md) |
| R10 | 330 | 1 → Net-(D4-A), 2 → Net-(LOG1-A) | Only D4 and R10 share Net-(D4-A) | [B4](../../../functional_block_indicator_activity/example/example_0964/README.md) |
| R11 | 1k | 1 → Net-(D5-A), 2 → Net-(RTK1-A) | Only D5 and R11 share Net-(D5-A) | [B6](../../../functional_block_indicator_activity/example/example_0965/README.md) |
| R12 | 2.2k | 1 → Net-(D6-A), 2 → Net-(PPS1-A) | Only D6 and R12 share Net-(D6-A) | [B7](../../../functional_block_indicator_activity/example/example_0649/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
