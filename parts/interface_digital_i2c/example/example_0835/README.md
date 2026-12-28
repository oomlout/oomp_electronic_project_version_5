<!-- atlas-category:start -->
# I²C · Adafruit Newxie Nine Controller Board - No Displays Included

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0835 · cef1e7

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_newxie_nine_controller_board_pcb_adafruit_newxie_nine_controller_board_rev_a_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_newxie_nine_controller_board_pcb_adafruit_newxie_nine_controller_board_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 228.6 × 31.75 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0173/README.md) |
| U1 | ESP32-S3-MINI-1-N4R2 | 22 → SDA, 25 → SCL | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0029/README.md) |
| U3 | MPR121 | 2 → SCL, 3 → SDA | Signal names on the same device | [B2](../../../functional_block_input_touch_mpr121/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Newxie Nine Controller Board - No Displays Included](summary.svg)](summary.svg)
<!-- atlas-category:end -->
