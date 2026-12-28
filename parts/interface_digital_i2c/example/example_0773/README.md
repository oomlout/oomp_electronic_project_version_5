<!-- atlas-category:start -->
# I²C · SparkFun Thing Plus - ESP32-S3

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0773 · bdaea9

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | Qwiic_RA | 3 → ESP8/SDA, 4 → ESP9/SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0155/README.md) |
| U10 | ThingPlus | 1 → ESP8/SDA, 2 → ESP9/SCL | Signal names on the same connector | [B29](../../../functional_block_connector_header_thing_plus/example/example_0008/README.md) |
| U3 | ESP32-S3-MINI | 12 → ESP8/SDA, 13 → ESP9/SCL | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0053/README.md) |
| U4 | MAX17048 | 7 → ESP9/SCL, 8 → ESP8/SDA | Signal names on the same device | [B26](../../../functional_block_battery_fuel_gauge/example/example_0026/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun Thing Plus - ESP32-S3](summary.svg)](summary.svg)
<!-- atlas-category:end -->
