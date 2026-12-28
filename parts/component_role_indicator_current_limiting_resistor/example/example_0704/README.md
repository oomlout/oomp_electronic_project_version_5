<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun Quadband GNSS RTK with Heading Breakout - LG580P (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0704 · d81fcc

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 4.7k | 1 → Net-(D1-A), 2 → Net-(JP2-A) | Only D1 and R4 share Net-(D1-A) | [B6](../../../functional_block_indicator_status_power/example/example_0328/README.md) |
| R3 | 1k | 1 → Net-(D2-A), 2 → Net-(JP5-A) | Only D2 and R3 share Net-(D2-A) | [B7](../../../functional_block_indicator_activity/example/example_0888/README.md) |
| R5 | 2.2k | 1 → Net-(D4-A), 2 → Net-(JP3-A) | Only D4 and R5 share Net-(D4-A) | [B8](../../../functional_block_indicator_activity/example/example_0649/README.md) |
| R10 | 330 | 1 → Net-(D8-A), 2 → Net-(JP6-A) | Only D8 and R10 share Net-(D8-A) | [B5](../../../functional_block_indicator_activity/example/example_0887/README.md) |
| R11 | 2.2k | 1 → Net-(D9-A), 2 → Net-(JP8-A) | Only D9 and R11 share Net-(D9-A) | [B4](../../../functional_block_indicator_activity/example/example_0886/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
