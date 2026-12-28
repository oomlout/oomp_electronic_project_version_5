<!-- atlas-category:start -->
# I²C · Adafruit CLUE n RF52840 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0398 · 60de65

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/README.md) · [Board pattern](../../../board_pattern_controller_multisensor/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 51.4 × 42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → D20/SDA, 4 → D19/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0077/README.md) |
| IC1 | LSM6DS33 | 2 → D19/SCL, 3 → D20/SDA | Signal names on the same device | [B10](../../../functional_block_sensor_motion_lsm6ds33/example/example_0002/README.md) |
| IC3 | LIS3MDL | 1 → D19/SCL, 11 → D20/SDA | Signal names on the same device | [B9](../../../functional_block_sensor_motion_lis3mdl/example/example_0003/README.md) |
| MB1 | MICRO:BIT_EDGE | P19 → D19/SCL, P20 → D20/SDA | Signal names on the same connector | [B30](../../../functional_block_connector_card_edge_microbit/example/example_0001/README.md) |
| MDBT1 | MDBT50 | 48 → D20/SDA, 49 → D19/SCL | Signal names on the same device | [B4](../../../functional_block_controller_module_nrf52840/example/example_0001/README.md) |
| U1 | SHT30 | 1 → D20/SDA, 4 → D19/SCL | Signal names on the same device | [B8](../../../functional_block_sensor_environmental_sht30/example/example_0002/README.md) |
| U3 | APDS-9960 | 1 → D20/SDA, 7 → D19/SCL | Signal names on the same device | [B11](../../../functional_block_sensor_optical_apds9960/example/example_0004/README.md) |
| U4 | BMP280 | 3 → D20/SDA, 4 → D19/SCL | Signal names on the same device | [B7](../../../functional_block_sensor_environmental_bmp280/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit CLUE n RF52840 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
