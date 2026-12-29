<!-- atlas-category:start -->
# I²C · ADXL343

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0656 · a404ce

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_adxl343_pcb_adxl343_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0024/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_adxl343_pcb_adxl343_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X970MIL | 4 → SCL, 5 → SDA/SDIO | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_0797/README.md) |
| Q3 | 2N7002D | 1 → SCL_3V, 3 → SDA/SDIO, 4 → SDA/SDIO_3V, 6 → SCL | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0039/README.md) |
| R8 | 10K | 5 → SDA/SDIO_3V, 6 → SDA/SDIO, 7 → SCL_3V, 8 → SCL | Signal names on the same device | [B1](../../../functional_block_configuration_resistor_network/example/example_0199/README.md) |
| U1 | ADXL343 | 13 → SDA/SDIO_3V, 14 → SCL_3V | Signal names on the same device | [B4](../../../functional_block_sensor_motion_adxl343/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on ADXL343](summary.svg)](summary.svg)
<!-- atlas-category:end -->
