<!-- atlas-category:start -->
# I²C · Spark Fun ENS160 BME280 Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0589 · 91f4a3

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Qwiic Right Angle | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0124/README.md) |
| J3 | Qwiic Right Angle | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0124/README.md) |
| J4 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0124/README.md) |
| U2 | ENS160 | P1 → SDA, P2 → SCL | Signal names on the same device | [B6](../../../functional_block_sensor_environmental_ens160/example/example_0002/README.md) |
| U3 | BME280 | 3 → SDA, 4 → SCL | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_bme280/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun ENS160 BME280 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
