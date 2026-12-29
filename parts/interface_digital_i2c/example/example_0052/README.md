<!-- atlas-category:start -->
# I²C · SparkFun BMP384

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0052 · 0c4fe4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The rectangle shows the measured bounds only.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0002/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0002/README.md) |
| J3 | 1X07_NO_SILK | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B6](../../../functional_block_connector_header_auxiliary/example/example_0003/README.md) |
| U1 | BMP384 | 2 → SCK/SCL, 4 → SDI/SDA | Signal names on the same device | [B2](../../../functional_block_sensor_environmental_bmp384/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun BMP384](summary.svg)](summary.svg)
<!-- atlas-category:end -->
