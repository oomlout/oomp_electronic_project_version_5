<!-- atlas-category:start -->
# I²C · Adafruit Feather n RF52840 Sense

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0043 · 09ee16

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_n_rf52840_sense_pcb_adafruit_feather_n_rf52840_sense_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_n_rf52840_sense_pcb_adafruit_feather_n_rf52840_sense_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | LSM6DS33 | 2 → SCL, 3 → SDA | Signal names on the same device | [B11](../../../functional_block_sensor_motion_lsm6ds33/example/example_0001/README.md) |
| IC3 | LIS3MDL | 1 → SCL, 11 → SDA | Signal names on the same device | [B10](../../../functional_block_sensor_motion_lis3mdl/example/example_0002/README.md) |
| MDBT1 | MDBT50 | 27 → SCL, 29 → SDA | Signal names on the same device | [B6](../../../functional_block_controller_module_mdbt50/example/example_0001/README.md) |
| MS1 | FEATHERWING_NODIM | 17 → SDA, 18 → SCL | Signal names on the same connector | [B21](../../../functional_block_connector_feather/example/example_0001/README.md) |
| R7 | 4.7K | 3 → SDA, 4 → SCL | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0012/README.md) |
| U1 | APDS-9960 | 1 → SDA, 7 → SCL | Signal names on the same device | [B12](../../../functional_block_sensor_optical_apds9960/example/example_0001/README.md) |
| U4 | SHT30 | 1 → SDA, 4 → SCL | Signal names on the same device | [B9](../../../functional_block_sensor_environmental_sht30/example/example_0001/README.md) |
| U5 | BMP280 | 3 → SDA, 4 → SCL | Signal names on the same device | [B8](../../../functional_block_sensor_environmental_bmp280/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Feather n RF52840 Sense](summary.svg)](summary.svg)
<!-- atlas-category:end -->
