<!-- atlas-category:start -->
# I²C · Adafruit Feather ESP32 S2rse TFT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0648 · a2d62c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QTRA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0128/README.md) |
| JP3 | HEADER-1X12_MIN | 11 → SCL, 12 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0128/README.md) |
| R13 | 10K Pack | 2 → SCL, 3 → SDA | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0197/README.md) |
| U1 | ESP32-S2-MODULE_MINI | 7 → SDA, 8 → SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0020/README.md) |
| U4 | BME280 | 3 → SDA, 4 → SCL | Signal names on the same device | [B11](../../../functional_block_sensor_environmental_bme280/example/example_0006/README.md) |
| X2 | MAX17048/T | 7 → SCL, 8 → SDA | Signal names on the same connector | [B24](../../../functional_block_battery_fuel_gauge/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Feather ESP32 S2rse TFT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
