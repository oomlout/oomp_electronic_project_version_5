<!-- atlas-category:start -->
# I²C · Adafruit DRV2605 L STEMMA QT

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0087 · 136941

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_drv2605_pcb_adafruit_drv2605_l_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_drive_haptic/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_drv2605_pcb_adafruit_drv2605_l_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0019/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0019/README.md) |
| JP2 | HEADER-1X576MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0019/README.md) |
| R3 | 10K | 6 → SDA, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0027/README.md) |
| U1 | DRV2605LDGS | 2 → SCL, 3 → SDA | Signal names on the same device | [B3](../../../functional_block_drive_haptic_drv2605l/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit DRV2605 L STEMMA QT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
