<!-- atlas-category:start -->
# I²C · Spark Fun Qwiic CO2 Sensor SCD40

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0208 · 31610c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_co2_sensor_scd4_x_spark_fun_qwiic_co2_sensor_scd40_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_co2_sensor_scd4_x_spark_fun_qwiic_co2_sensor_scd40_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0048/README.md) |
| J2 | QWIIC_RA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0048/README.md) |
| J3 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0048/README.md) |
| U1 | SCD40/1 | 9 → SCL, 10 → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_scd4x/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Qwiic CO2 Sensor SCD40](summary.svg)](summary.svg)
<!-- atlas-category:end -->
