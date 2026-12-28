<!-- atlas-category:start -->
# I²C · Adafruit Brain Craft HAT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0559 · 8bab97

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current/README.md) · [Board pattern](../../../board_pattern_shield_audio_display/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 56.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 1 → SDA, 2 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0108/README.md) |
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0108/README.md) |
| IC3 | WM8960 | 17 → SCL, 18 → SDA | Signal names on the same device | [B35](../../../functional_block_audio_codec_wm8960/example/example_0001/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_HAT_SMTTHM_SLOTS | 3 → SDA, 5 → SCL, S3 → SDA, S5 → SCL | Signal names on the same connector | [B48](../../../functional_block_connector_header_raspberry_pi/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Brain Craft HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
