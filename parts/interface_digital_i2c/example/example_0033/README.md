<!-- atlas-category:start -->
# I²C · SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0033 · 087d07

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| H1 | RedBoard | D18 → IO26/SDA, D19 → IO27/SCL | Signal names on the same connector | [B71](../../../functional_block_connector_header_redboard/example/example_0001/README.md) |
| J1 | Qwiic_RA | 3 → IO26/SDA, 4 → IO27/SCL | Signal names on the same connector | [B7](../../../functional_block_connector_i2c_qwiic/example/example_0011/README.md) |
| J10 | Conn_01x10 | 9 → IO26/SDA, 10 → IO27/SCL | Signal names on the same connector | [B7](../../../functional_block_connector_i2c_qwiic/example/example_0011/README.md) |
| J5 | Conn_01x22_FPC_0.5mm_Vertical | 2 → IO26/SDA, 3 → IO27/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_camera/example/example_0004/README.md) |
| J6 | Conn_01x22_FPC_0.5mm_Vertical | 2 → IO26/SDA, 3 → IO27/SCL | Signal names on the same connector | [B66](../../../functional_block_connector_display/example/example_0002/README.md) |
| U1 | ESP32-P4 | 55 → IO26/SDA, 56 → IO27/SCL | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_esp32_p4/example/example_0001/README.md) |
| U8 | MAX17048 | 7 → IO27/SCL, 8 → IO26/SDA | Signal names on the same device | [B60](../../../functional_block_battery_fuel_gauge/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)](summary.svg)](summary.svg)
<!-- atlas-category:end -->
