<!-- atlas-category:start -->
# I²C · Spark Fun Color Sensor OPT4048 Mini

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0708 · b0346a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_tristimulus_color_sensor_opt4048_spark_fun_color_sensor_opt4048_mini_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_colour/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_tristimulus_color_sensor_opt4048_spark_fun_color_sensor_opt4048_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 12.7 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_05NO_SILK | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0099/README.md) |
| J4 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0099/README.md) |
| J5 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0099/README.md) |
| U1 | OPT4048 | P5 → SCL, P8 → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_optical_opt4048/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Color Sensor OPT4048 Mini](summary.svg)](summary.svg)
<!-- atlas-category:end -->
