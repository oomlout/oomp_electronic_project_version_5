<!-- atlas-category:start -->
# I²C · Adafruit Fun House

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0711 · b0b20e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/README.md) · [Board pattern](../../../board_pattern_controller_multisensor/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 55.88 × 85.1468 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0143/README.md) |
| U1 | DPS3 | 3 → SDA, 4 → SCL | Signal names on the same device | [B10](../../../functional_block_sensor_environmental/example/example_0001/README.md) |
| U3 | ESP32-S2-MODULE_WROVER | 27 → SCL, 28 → SDA | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0024/README.md) |
| U5 | AHT20 | 3 → SCL, 4 → SDA | Signal names on the same device | [B11](../../../functional_block_sensor_environmental_aht20/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Fun House](summary.svg)](summary.svg)
<!-- atlas-category:end -->
