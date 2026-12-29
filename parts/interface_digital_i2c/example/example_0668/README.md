<!-- atlas-category:start -->
# I²C · SparkFun Qwiic CCS811 and BME280

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0668 · a733a2

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_bme280_ccs811_combo_css811_bme280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_bme280_ccs811_combo_css811_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Qwiic Right Angle | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0001/README.md) |
| J3 | Qwiic Right Angle | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0001/README.md) |
| J4 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0001/README.md) |
| U2 | CCS811 | 9 → SDA, 10 → SCL | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_ccs811/example/example_0006/README.md) |
| U3 | BME280 | 3 → SDA, 4 → SCL | Signal names on the same device | [B2](../../../functional_block_sensor_environmental_bme280/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun Qwiic CCS811 and BME280](summary.svg)](summary.svg)
<!-- atlas-category:end -->
