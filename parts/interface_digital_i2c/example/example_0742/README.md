<!-- atlas-category:start -->
# I²C · Spark Fun Refrigerator Gas Sensor ZMOD4450

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0742 · b68908

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_refrigeration_gas_sensor_zmod4450_qwiic_spark_fun_refrigerator_gas_sensor_zmod4450_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_air_quality/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_refrigeration_gas_sensor_zmod4450_qwiic_spark_fun_refrigerator_gas_sensor_zmod4450_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_041X04_NO_SILK | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0150/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0150/README.md) |
| J4 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0150/README.md) |
| U1 | ZMOD4450 Refrigeration Gas Sensor | 1 → SCL, 2 → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_zmod4450/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Refrigerator Gas Sensor ZMOD4450](summary.svg)](summary.svg)
<!-- atlas-category:end -->
