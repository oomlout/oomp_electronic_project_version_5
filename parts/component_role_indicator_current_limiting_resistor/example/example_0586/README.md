<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun OpenScale - IoT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0586 · b49130

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 1k | 1 → Net-(D1-A), 2 → Net-(JP6-A) | Only D1 and R4 share Net-(D1-A) | [B7](../../../functional_block_indicator_activity/example/example_0807/README.md) |
| R3 | 1k | 1 → Net-(D2-A), 2 → Net-(JP3-A) | Only D2 and R3 share Net-(D2-A) | [B9](../../../functional_block_indicator_activity/example/example_0808/README.md) |
| R6 | 4.7k | 1 → Net-(D3-A), 2 → Net-(JP4-A) | Only D3 and R6 share Net-(D3-A) | [B8](../../../functional_block_indicator_status_power/example/example_0331/README.md) |
| R21 | 2.2k | 1 → Net-(D5-A), 2 → Net-(JP1-A) | Only D5 and R21 share Net-(D5-A) | [B6](../../../functional_block_indicator_activity/example/example_0806/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
