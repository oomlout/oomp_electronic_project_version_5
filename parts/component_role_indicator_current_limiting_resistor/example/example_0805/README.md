<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun GNSS NEO M9 N

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0805 · f8875f

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/README.md) · [Board pattern](../../../board_pattern_gnss_function_card/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 1k | 1 → Net-(LED1-PadA), 2 → Net-(PPS0-Pad1) | Only LED1 and R11 share Net-(LED1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0382/README.md) |
| R1 | 1k | 1 → Net-(LED2-PadA), 2 → Net-(PWR\0-Pad1) | Only LED2 and R1 share Net-(LED2-PadA) | [B5](../../../functional_block_indicator_status_power/example/example_0362/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
