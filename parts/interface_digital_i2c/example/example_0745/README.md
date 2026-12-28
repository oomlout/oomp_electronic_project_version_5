<!-- atlas-category:start -->
# I²C · Spark Fun ESP8266 Thinga

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0745 · b75af0

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp8266/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 55.372 × 25.908 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP5 | I2C | 3 → GPIO2/SDA, 4 → GPIO14/SCL | Signal names on the same connector | [B29](../../../functional_block_connector_header/example/example_2559/README.md) |
| U1 | ESP8266 | 9 → GPIO14/SCL, 14 → GPIO2/SDA | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp8266/example/example_0004/README.md) |
| U5 | DNP | 5 → GPIO2/SDA, 6 → GPIO14/SCL | Signal names on the same device | [B44](../../../functional_block_security_authentication/example/example_0009/README.md) |
| U6 | DNP | 1 → GPIO14/SCL, 6 → GPIO2/SDA | Signal names on the same device | [B9](../../../functional_block_sensor_environmental_tmp1021/example/example_0001/README.md) |
| U7 | DNP | 4 → GPIO14/SCL, 6 → GPIO2/SDA | Signal names on the same device | [B10](../../../functional_block_sensor_optical_tsl2561/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun ESP8266 Thinga](summary.svg)](summary.svg)
<!-- atlas-category:end -->
