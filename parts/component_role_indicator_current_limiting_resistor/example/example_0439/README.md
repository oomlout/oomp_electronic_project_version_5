<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun u blox GNSS MAX M10 S

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0439 · 87ed09

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_u_blox_max_m10_s_spark_fun_u_blox_gnss_max_m10_s_current/README.md) · [Board pattern](../../../board_pattern_gnss_i2c_uart/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_u_blox_max_m10_s_spark_fun_u_blox_gnss_max_m10_s_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 1k | 1 → Net-(D1-PadA), 2 → Net-(PPS_LED0-Pad1) | Only D1 and R11 share Net-(D1-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0682/README.md) |
| R1 | 1k | 1 → Net-(LED2-PadA), 2 → Net-(PWR0-Pad1) | Only LED2 and R1 share Net-(LED2-PadA) | [B5](../../../functional_block_indicator_status_power/example/example_0362/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
