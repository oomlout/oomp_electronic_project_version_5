<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Polar Heart Rate

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0243 · 4ed183

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 750 | 1 → 5V, 2 → Net-(LED1-PadA) | Only LED1 and R5 share Net-(LED1-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0529/README.md) |
| R1 | 750 | 1 → 5V, 2 → Net-(LED2-PadA) | Only LED2 and R1 share Net-(LED2-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0531/README.md) |
| R3 | 750 | 1 → 5V, 2 → Net-(LED3-PadA) | Only LED3 and R3 share Net-(LED3-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0530/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
