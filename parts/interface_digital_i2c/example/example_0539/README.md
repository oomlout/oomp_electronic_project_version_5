<!-- atlas-category:start -->
# I²C · Adafruit MEMENTO Camera Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0539 · 85c8a3

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/README.md) · [Board pattern](../../../board_pattern_camera_digital/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md) |
| IC3 | AW9523 | 19 → SCL, 20 → SDA | Signal names on the same device | [B83](../../../functional_block_logic_io_expander/example/example_0001/README.md) |
| IC4 | LIS3DH | 4 → SCL, 6 → SDA | Signal names on the same device | [B13](../../../functional_block_sensor_motion_lis3dh/example/example_0006/README.md) |
| U3 | ESP32-S3-MINI-1-N4R2 | 28 → SCL, 29 → SDA | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_esp32/example/example_0015/README.md) |
| X2 | CAMERA_OV2640 | 3 → SDA, 5 → SCL | Signal names on the same connector | [B65](../../../functional_block_connector_camera/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit MEMENTO Camera Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
