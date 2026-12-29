<!-- atlas-category:start -->
# I²C · Spark Fun Micro Pressure Sensor

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0581 · 900173

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_pressure_sensor_spark_fun_micro_pressure_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_fluid_pressure/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_pressure_sensor_spark_fun_micro_pressure_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Qwiic | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0123/README.md) |
| J2 | Qwiic | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0123/README.md) |
| J3 | I2C_STANDARD_NO_SILK | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0123/README.md) |
| U1 | MPR Series | 2 → SDA, 3 → SCL | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_mprseriespressurei2c/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Micro Pressure Sensor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
