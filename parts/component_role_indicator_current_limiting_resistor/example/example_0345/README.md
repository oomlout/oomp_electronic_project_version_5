<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Ardumoto

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0345 · 6efdcc

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_ardumoto_motor_driver_shield_spark_fun_ardumoto_current/README.md) · [Board pattern](../../../board_pattern_driver_motor/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ardumoto_motor_driver_shield_spark_fun_ardumoto_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 1k | 1 → Net-(D10-PadA), 2 → PWMA | Only D10 and R6 share Net-(D10-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0606/README.md) |
| R7 | 1k | 1 → Net-(D11-PadA), 2 → DIRA | Only D11 and R7 share Net-(D11-PadA) | [B10](../../../functional_block_indicator_activity/example/example_0600/README.md) |
| R8 | 1k | 1 → Net-(D12-PadA), 2 → DIRB | Only D12 and R8 share Net-(D12-PadA) | [B11](../../../functional_block_indicator_activity/example/example_0601/README.md) |
| R5 | 1k | 1 → Net-(D9-PadA), 2 → PWMB | Only D9 and R5 share Net-(D9-PadA) | [B12](../../../functional_block_indicator_activity/example/example_0602/README.md) |
| R1 | 1k | 1 → Net-(LED1-PadA), 2 → OUT1 | Only LED1 and R1 share Net-(LED1-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0599/README.md) |
| R4 | 1k | 1 → Net-(LED2-PadA), 2 → OUT4 | Only LED2 and R4 share Net-(LED2-PadA) | [B13](../../../functional_block_indicator_activity/example/example_0603/README.md) |
| R2 | 1k | 1 → Net-(LED3-PadC), 2 → OUT1 | Only LED3 and R2 share Net-(LED3-PadC) | [B14](../../../functional_block_indicator_activity/example/example_0604/README.md) |
| R3 | 1k | 1 → Net-(LED4-PadC), 2 → OUT4 | Only LED4 and R3 share Net-(LED4-PadC) | [B8](../../../functional_block_indicator_activity/example/example_0605/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
