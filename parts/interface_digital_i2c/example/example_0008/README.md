<!-- atlas-category:start -->
# I²C · Spark Fun Watershed Monitor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0008 · 02bc7c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md) · [Board pattern](../../../board_pattern_data_logger_environment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J10 | QWIIC_RIGHT_ANGLE | 3 → SDA_OUT, 4 → SCL_OUT | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0006/README.md) |
| J3 | QWIIC_RIGHT_ANGLE | 3 → ESP_IO21/SDA, 4 → ESP_IO22/SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0007/README.md) |
| J8 | CONN_041X04_NO_SILK_NO_POP | 1 → ESP_IO22/SCL, 2 → ESP_IO21/SDA | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0007/README.md) |
| U1 | ESP-WROOM-3232D | 33 → ESP_IO21/SDA, 36 → ESP_IO22/SCL | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0037/README.md) |
| U10 | DNP | 1 → SCL_OUT, 16 → SDA_OUT | Signal names on the same device | [B13](../../../functional_block_sensor_magnetic_mmc5983/example/example_0001/README.md) |
| U12 | NAU7802SOIC | 13 → SCL_OUT, 14 → SDA_OUT | Signal names on the same device | [B16](../../../functional_block_analog_adc_nau7802/example/example_0001/README.md) |
| U5 | BME680 | 3 → SDA_OUT, 4 → SCL_OUT | Signal names on the same device | [B12](../../../functional_block_sensor_environmental_bme680/example/example_0005/README.md) |
| U6 | 9DoF IMU | 23 → SCL_1V8, 24 → SDA_1V8 | Signal names on the same device | [B14](../../../functional_block_sensor_motion_icm20948/example/example_0001/README.md) |
| U9 | DNP | P13 → SCL_OUT, P14 → SDA_OUT | Signal names on the same device | [B15](../../../functional_block_sensor_motion_ism330/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Watershed Monitor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
