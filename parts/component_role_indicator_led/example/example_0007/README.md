<!-- atlas-category:start -->
# Indicator LED · Spark Fun Watershed Monitor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0007 · 02bc7c

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md) · [Board pattern](../../../board_pattern_data_logger_environment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | DNP | A → 3.3V, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_status_power/example/example_0153/README.md) |
| D3 | Yellow | A → Net-(CHG0-Pad2), C → Net-(U3-STAT) | Two-terminal LED in an indicator circuit | [B82](../../../functional_block_indicator_status/example/example_0361/README.md) |
| D4 | BLUE | A → ESP_IO2/STAT, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0358/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
