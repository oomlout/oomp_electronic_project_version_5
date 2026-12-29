<!-- atlas-category:start -->
# I²C · SparkFun BME680

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0645 · a1aca7

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The rectangle shows the measured bounds only.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | I2C | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0001/README.md) |
| J2 | SPI | 2 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B6](../../../functional_block_connector_header_auxiliary/example/example_0002/README.md) |
| J5 | QWIIC | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0001/README.md) |
| J7 | QWIIC | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0001/README.md) |
| U1 | BME680 Air Quality Sensor | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same device | [B2](../../../functional_block_sensor_environmental_bme680/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun BME680](summary.svg)](summary.svg)
<!-- atlas-category:end -->
