<!-- atlas-category:start -->
# I²C · Adafruit E Ink Bonnet for Raspberry Pi

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0049 · 0b993b

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.734 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 1 → SDA, 2 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0013/README.md) |
| CONN2 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0013/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 3 → SDA, 5 → SCL, S3 → SDA, S5 → SCL | Signal names on the same connector | [B13](../../../functional_block_connector_host_raspberry_pi/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit E Ink Bonnet for Raspberry Pi](summary.svg)](summary.svg)
<!-- atlas-category:end -->
