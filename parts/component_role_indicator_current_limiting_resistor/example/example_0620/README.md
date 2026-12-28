<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun GPS ZED F9 K

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0620 · bd1177

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_dead_reckoning_zed_f9_k_spark_fun_gps_zed_f9_k_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_dead_reckoning_zed_f9_k_spark_fun_gps_zed_f9_k_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R17 | 1KOHM-0402-1/16W-1% | 1 → Net-(PWR0-Pad2), 2 → Net-(D4-PadC) | Only D4 and R17 share Net-(D4-PadC) | [B12](../../../functional_block_indicator_status_power/example/example_0315/README.md) |
| R18 | 1KOHM-0402-1/16W-1% | 1 → Net-(PPS0-Pad2), 2 → Net-(D5-PadC) | Only D5 and R18 share Net-(D5-PadC) | [B9](../../../functional_block_indicator_activity/example/example_0820/README.md) |
| R19 | 1KOHM-0402-1/16W-1% | 1 → Net-(R19-Pad1), 2 → Net-(D6-PadC) | Only D6 and R19 share Net-(D6-PadC) | [B10](../../../functional_block_indicator_activity/example/example_0821/README.md) |
| R20 | 1KOHM-0402-1/16W-1% | 1 → Net-(GEO0-Pad2), 2 → Net-(D7-PadC) | Only D7 and R20 share Net-(D7-PadC) | [B11](../../../functional_block_indicator_activity/example/example_0822/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
