<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun IR Thermometer Eval MLX90614

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0301 · d48ffd

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_ir_thermometer_evaluation_board_mlx90614_spark_fun_ir_thermometer_eval_mlx90614_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_infrared/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ir_thermometer_evaluation_board_mlx90614_spark_fun_ir_thermometer_eval_mlx90614_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → RST, 2 → 3.3V | Reset connected to 3.3V | [B1](../../../functional_block_programming_reset/example/example_0204/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
