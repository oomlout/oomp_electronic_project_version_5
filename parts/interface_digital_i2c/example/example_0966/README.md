<!-- atlas-category:start -->
# I²C · Adafruit Mag Tag 2.9in

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0966 · f32d71

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mag_tag_pcbs_adafruit_mag_tag_2_9in_current/README.md) · [Board pattern](../../../board_pattern_display_e_paper/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mag_tag_pcbs_adafruit_mag_tag_2_9in_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 80.01 × 53.3432 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md) |
| IC4 | LIS3DH | 4 → SCL, 6 → SDA | Signal names on the same device | [B12](../../../functional_block_sensor_motion_lis3dh/example/example_0012/README.md) |
| U3 | ESP32-S2-WROVER | 27 → SDA, 28 → SCL | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_esp32/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Mag Tag 2.9in](summary.svg)](summary.svg)
<!-- atlas-category:end -->
