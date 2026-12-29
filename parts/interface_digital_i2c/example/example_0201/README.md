<!-- atlas-category:start -->
# I²C · Spark Fun Qwiic Accelerometer BMA400

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0201 · 2f360f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_accelerometer_bma400_spark_fun_qwiic_accelerometer_bma400_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_accelerometer_bma400_spark_fun_qwiic_accelerometer_bma400_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → SDA/PICO, 4 → SCL/SCK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0085/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → SDA/PICO, 4 → SCL/SCK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0085/README.md) |
| J3 | CONN_06NO_SILK_NO_POP | 3 → SDA/PICO, 4 → SCL/SCK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0085/README.md) |
| U1 | BMA400 | 2 → SDA/PICO, 12 → SCL/SCK | Signal names on the same device | [B4](../../../functional_block_sensor_motion_bma400/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Qwiic Accelerometer BMA400](summary.svg)](summary.svg)
<!-- atlas-category:end -->
