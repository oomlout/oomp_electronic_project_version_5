<!-- atlas-category:start -->
# LED current-limiting resistor · ADXL345 Eval Board v11

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0665 · ca26dd

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/README.md) · [Board pattern](../../../board_pattern_sensor_evaluation_accelerometer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 330 | 1 → Net-(LED1-PadA), 2 → STAT1 | Only LED1 and R6 share Net-(LED1-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0857/README.md) |
| R7 | 330 | 1 → Net-(LED2-PadA), 2 → STAT2 | Only LED2 and R7 share Net-(LED2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0858/README.md) |
| R8 | 330 | 1 → Net-(LED3-PadA), 2 → STAT3 | Only LED3 and R8 share Net-(LED3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0859/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
