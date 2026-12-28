<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun ZED F9 R Phat

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0654 · c6fe3e

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_phat_zed_f9_r_spark_fun_zed_f9_r_phat_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_phat_zed_f9_r_spark_fun_zed_f9_r_phat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R9 | 1k | 1 → Net-(JP1-Pad2), 2 → Net-(D1-PadC) | Only D1 and R9 share Net-(D1-PadC) | [B11](../../../functional_block_indicator_status_power/example/example_0323/README.md) |
| R10 | 2.2k | 1 → Net-(JP2-Pad2), 2 → Net-(D2-PadC) | Only D2 and R10 share Net-(D2-PadC) | [B8](../../../functional_block_indicator_activity/example/example_0514/README.md) |
| R11 | 2.2k | 1 → Net-(JP3-Pad2), 2 → Net-(D3-PadC) | Only D3 and R11 share Net-(D3-PadC) | [B9](../../../functional_block_indicator_activity/example/example_0515/README.md) |
| R12 | 2.2k | 1 → Net-(JP4-Pad2), 2 → Net-(D4-PadC) | Only D4 and R12 share Net-(D4-PadC) | [B10](../../../functional_block_indicator_activity/example/example_0516/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
