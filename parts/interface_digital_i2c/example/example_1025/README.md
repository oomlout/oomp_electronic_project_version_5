<!-- atlas-category:start -->
# I²C · Spark Fun Thing Plus ESP32 WROOM C

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1025 · feec75

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | QWIIC_RA | 3 → ESP_21/TP_SDA, 4 → ESP_22/TP_SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0201/README.md) |
| J5 | THING_PLUS_LOGICAL | 1 → ESP_21/TP_SDA, 2 → ESP_22/TP_SCL | Signal names on the same connector | [B23](../../../functional_block_connector_header_thing_plus/example/example_0015/README.md) |
| U2 | ESP-WROOM-3232D-NARROW | 33 → ESP_21/TP_SDA, 36 → ESP_22/TP_SCL | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0057/README.md) |
| U4 | MAX17048 | 7 → ESP_22/TP_SCL, 8 → ESP_21/TP_SDA | Signal names on the same device | [B19](../../../functional_block_battery_fuel_gauge/example/example_0034/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Thing Plus ESP32 WROOM C](summary.svg)](summary.svg)
<!-- atlas-category:end -->
