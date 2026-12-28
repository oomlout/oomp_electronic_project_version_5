<!-- atlas-category:start -->
# I²C · Spark Fun Io T Red Board ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0256 · 3ccaa4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J13 | QWIIC_RIGHT_ANGLE | 3 → ESP32_SDA, 4 → ESP32_SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0060/README.md) |
| J5 | M10NO_SILK | 1 → ESP32_SCL, 2 → ESP32_SDA | Signal names on the same connector | [B73](../../../functional_block_connector_header_io/example/example_0007/README.md) |
| J6 | CONN_10SMD_COMBO-FEMALE | 1A → ESP32_SCL, 1B → ESP32_SCL, 2A → ESP32_SDA, 2B → ESP32_SDA | Signal names on the same connector | [B72](../../../functional_block_connector_header_io/example/example_0006/README.md) |
| U1 | ESP-WROOM-3232D | 33 → ESP32_SDA, 36 → ESP32_SCL | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_esp32/example/example_0044/README.md) |
| U6 | MAX17048 | 7 → ESP32_SCL, 8 → ESP32_SDA | Signal names on the same device | [B52](../../../functional_block_battery_fuel_gauge/example/example_0017/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Io T Red Board ESP32](summary.svg)](summary.svg)
<!-- atlas-category:end -->
