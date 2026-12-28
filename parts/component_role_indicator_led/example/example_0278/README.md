<!-- atlas-category:start -->
# Indicator LED · Spark Fun Polar Heart Rate

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0278 · 4ed183

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Green | A → Net-(LED1-PadA), C → STAT | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0529/README.md) |
| LED2 | Red | A → Net-(LED2-PadA), C → TXLED | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0531/README.md) |
| LED3 | Green | A → Net-(LED3-PadA), C → RXLED | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0530/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
