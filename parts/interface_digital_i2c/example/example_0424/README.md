<!-- atlas-category:start -->
# I²C · SparkFun Thing Plus - ESP32-C5

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0424 · 69d444

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Qwiic_RA | 3 → IO23/SDA, 4 → IO24/SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0097/README.md) |
| U1 | ESP32-C5-WROOM-1 | 21 → IO23/SDA, 23 → IO24/SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0046/README.md) |
| U3 | ThingPlus | 1 → IO23/SDA, 2 → IO24/SCL | Signal names on the same connector | [B34](../../../functional_block_connector_header_thing_plus/example/example_0004/README.md) |
| U6 | MAX17048 | 7 → IO24/SCL, 8 → IO23/SDA | Signal names on the same device | [B22](../../../functional_block_battery_fuel_gauge/example/example_0019/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun Thing Plus - ESP32-C5](summary.svg)](summary.svg)
<!-- atlas-category:end -->
