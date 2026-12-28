<!-- atlas-category:start -->
# I²C · Spark Fun Blynk Board ESP8266

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0471 · 73e883

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.038 × 41.91 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP29 | JST-4 | 1 → 2/SDA, 4 → 14/SCL | Signal names on the same connector | [B40](../../../functional_block_connector_contact/example/example_0272/README.md) |
| JP30 | DNP | 3 → 2/SDA, 4 → 14/SCL | Signal names on the same connector | [B52](../../../functional_block_connector_header/example/example_2101/README.md) |
| U2 | ESP8266 | 9 → 14/SCL, 14 → 2/SDA | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp8266/example/example_0003/README.md) |
| U6 | SI7021 | SCK → 14/SCL, DATA → 2/SDA | Signal names on the same device | [B9](../../../functional_block_sensor_environmental_si7021/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Blynk Board ESP8266](summary.svg)](summary.svg)
<!-- atlas-category:end -->
