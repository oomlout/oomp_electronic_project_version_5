<!-- atlas-category:start -->
# I²C · Adafruit Qualia S3 RGB666

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0629 · 9d26c0

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 57.15 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md) |
| IC1 | PCA9554PW | 14 → SCL, 15 → SDA | Signal names on the same device | [B39](../../../functional_block_interface_io_expander_pca9554/example/example_0001/README.md) |
| J1 | 40P_FPC_BOTCON | 36 → SDA, 37 → SCL | Signal names on the same connector | [B30](../../../functional_block_connector_flex/example/example_0007/README.md) |
| R10 | 5.1K Pack | 5 → SDA, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0189/README.md) |
| U3 | ESP32-S3-WROOM | 11 → SCL, 12 → SDA | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_esp32/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Qualia S3 RGB666](summary.svg)](summary.svg)
<!-- atlas-category:end -->
