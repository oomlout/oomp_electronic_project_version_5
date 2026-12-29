<!-- atlas-category:start -->
# I²C · Spark Fun IR Thermometer Eval MLX90614

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0846 · d48ffd

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_ir_thermometer_evaluation_board_mlx90614_spark_fun_ir_thermometer_eval_mlx90614_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_infrared/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ir_thermometer_evaluation_board_mlx90614_spark_fun_ir_thermometer_eval_mlx90614_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | PORTC | 7 → SDA, 8 → SCL | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_2714/README.md) |
| U1 | MLX90614_ | 1 → SCL, 2 → SDA | Signal names on the same device | [B7](../../../functional_block_sensor_optical_mlx90614/example/example_0001/README.md) |
| U2 | ATMEGA328 | 27 → SDA, 28 → SCL | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0038/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun IR Thermometer Eval MLX90614](summary.svg)](summary.svg)
<!-- atlas-category:end -->
