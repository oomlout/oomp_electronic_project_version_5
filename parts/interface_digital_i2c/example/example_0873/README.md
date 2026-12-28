<!-- atlas-category:start -->
# I²C · Adafruit Triple LED Matrix Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0873 · dbeb55

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/README.md) · [Board pattern](../../../board_pattern_display_shield_matrix/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.7 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_2X20_THMSMT | 3 → SDA, 5 → SCL, S3 → SDA, S5 → SCL | Signal names on the same connector | [B6](../../../functional_block_connector_host_raspberry_pi/example/example_0019/README.md) |
| U2 | 74AHCT245 | 2 → SDA, 3 → SCL | Signal names on the same device | [B9](../../../functional_block_logic_bus_transceiver/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Triple LED Matrix Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
