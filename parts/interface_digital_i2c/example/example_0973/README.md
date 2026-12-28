<!-- atlas-category:start -->
# I²C · Adafruit Feather ESP32 C6

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0973 · f454df

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | JST SH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0196/README.md) |
| JP3 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0196/README.md) |
| R3 | 10K | 1 → SCL, 2 → SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0294/README.md) |
| U1 | ESP32-C6-MINI_MINI | 24 → SCL, 25 → SDA | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0032/README.md) |
| U4 | AHT20-F | 3 → SCL, 4 → SDA | Signal names on the same device | [B9](../../../functional_block_sensor_environmental_aht20/example/example_0003/README.md) |
| X2 | MAX17048/T | 7 → SCL, 8 → SDA | Signal names on the same connector | [B20](../../../functional_block_battery_fuel_gauge/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Feather ESP32 C6](summary.svg)](summary.svg)
<!-- atlas-category:end -->
