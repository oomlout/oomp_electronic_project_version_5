<!-- atlas-category:start -->
# I²C · Adafruit Metro ESP32 S2

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0677 · aa550e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0135/README.md) |
| IC2 | LC709203F | 7 → SDA, 8 → SCL | Signal names on the same device | [B24](../../../functional_block_battery_fuel_gauge/example/example_0006/README.md) |
| IOH0 | 20611 | 1 → SCL, 2 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0135/README.md) |
| R1 | 10K | 3 → SCL, 4 → SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0210/README.md) |
| U3 | ESP32-S2-WROVER | 27 → SDA, 28 → SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Metro ESP32 S2](summary.svg)](summary.svg)
<!-- atlas-category:end -->
