<!-- atlas-category:start -->
# I²C · Spark Fun BME280 Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0792 · c26c82

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_bme280_breakout_board_spark_fun_bme280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_bme280_breakout_board_spark_fun_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 12.7 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | I2C_STANDARD_NO_SILK | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_2626/README.md) |
| JP2 | M06NO_SILK_FEMALE_PTH | 2 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_2627/README.md) |
| U1 | BME280 | P$3 → SDI/SDA, P$4 → SCK/SCL | Signal names on the same device | [B2](../../../functional_block_sensor_environmental_bme280/example/example_0017/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun BME280 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
