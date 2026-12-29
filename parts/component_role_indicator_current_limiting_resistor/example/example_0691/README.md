<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun IR Thermometer Eval MLX90614

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0691 · d48ffd

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_ir_thermometer_evaluation_board_mlx90614_spark_fun_ir_thermometer_eval_mlx90614_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_infrared/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ir_thermometer_evaluation_board_mlx90614_spark_fun_ir_thermometer_eval_mlx90614_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 330 | 1 → GND, 2 → Net-(LED1-PadC) | Only LED1 and R3 share Net-(LED1-PadC) | [B3](../../../functional_block_indicator_status_power/example/example_0332/README.md) |
| R4 | 330 | 1 → LED, 2 → Net-(LED2-PadC) | Only LED2 and R4 share Net-(LED2-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0870/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
