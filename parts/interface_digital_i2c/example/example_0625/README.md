<!-- atlas-category:start -->
# I²C · Adafruit ESP32 S3 8 MB No PSRAM

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0625 · 9b9739

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_esp32_s3_pcb_adafruit_esp32_s3_8_mb_no_psram_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | JST SH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0124/README.md) |
| IC1 | LC709203F/MH | C1 → SDA, C2 → SCL | Signal names on the same device | [B21](../../../functional_block_battery_fuel_gauge/example/example_0004/README.md) |
| JP3 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0124/README.md) |
| R3 | 10K | 1 → SCL, 2 → SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0185/README.md) |
| U1 | ESP32-S3-MINI-1 | 7 → SDA, 8 → SCL | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0017/README.md) |
| U4 | BME280 | 3 → SDA, 4 → SCL | Signal names on the same device | [B9](../../../functional_block_sensor_environmental_bme280/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ESP32 S3 8 MB No PSRAM](summary.svg)](summary.svg)
<!-- atlas-category:end -->
