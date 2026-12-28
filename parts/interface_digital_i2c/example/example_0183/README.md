<!-- atlas-category:start -->
# I²C · ESP32 BLDC Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0183 · 2ae693

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_bldc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 85.09 × 60.96 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | Breadboard Connector | 2 → ESP_22/TP_SCL, 3 → ESP_21/TP_SDA | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0043/README.md) |
| J7 | QWIIC_RIGHT_ANGLE | 3 → ESP_21/TP_SDA, 4 → ESP_22/TP_SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0043/README.md) |
| U3 | ESP-WROOM-3232D | 33 → ESP_21/TP_SDA, 36 → ESP_22/TP_SCL | Signal names on the same device | [B12](../../../functional_block_controller_microcontroller_esp32/example/example_0042/README.md) |
| U8 | TMAG5273 | 1 → ESP_22/TP_SCL, 6 → ESP_21/TP_SDA | Signal names on the same device | [B16](../../../functional_block_sensor_magnetic_mag5273/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on ESP32 BLDC Motor Driver](summary.svg)](summary.svg)
<!-- atlas-category:end -->
