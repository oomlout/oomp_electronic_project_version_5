<!-- atlas-category:start -->
# I²C · SparkFun CO2 Sensor - STC31 (Qwiic)

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0025 · 059954

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_co2_sensor_stc31_spark_fun_stc31_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_co2_sensor_stc31_spark_fun_stc31_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | Qwiic_RA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0128/README.md) |
| J4 | I2C | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0128/README.md) |
| J5 | Qwiic_RA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0128/README.md) |
| U3 | STC31 | 4 → SCL, 7 → SDA | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_stc31/example/example_0001/README.md) |
| U4 | SHTC3 | 2 → SCL, 3 → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_shtc3/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun CO2 Sensor - STC31 (Qwiic)](summary.svg)](summary.svg)
<!-- atlas-category:end -->
