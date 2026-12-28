<!-- atlas-category:start -->
# I²C · Adafruit Matrix Portal S3

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0051 · 0bf51b

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_matrix_portal_s3_pcb_adafruit_matrix_portal_s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0014/README.md) |
| R10 | 5.1K Pack | 5 → SDA, 8 → SCL | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0014/README.md) |
| U3 | ESP32-S3-WROOM | 9 → SDA, 10 → SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0001/README.md) |
| U4 | LIS3DHTR | 4 → SCL, 6 → SDA | Signal names on the same device | [B9](../../../functional_block_sensor_motion_lis3dhtr/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Matrix Portal S3](summary.svg)](summary.svg)
<!-- atlas-category:end -->
