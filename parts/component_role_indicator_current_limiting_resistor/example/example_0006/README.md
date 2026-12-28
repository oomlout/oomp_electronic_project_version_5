<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Watershed Monitor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0006 · 02bc7c

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md) · [Board pattern](../../../board_pattern_data_logger_environment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | DNP | 1 → Net-(PWR0-Pad2), 2 → Net-(D2-PadC) | Only D2 and R10 share Net-(D2-PadC) | [B8](../../../functional_block_indicator_status_power/example/example_0153/README.md) |
| R24 | 2.2k | 1 → GND, 2 → Net-(D4-PadC) | Only D4 and R24 share Net-(D4-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0358/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
