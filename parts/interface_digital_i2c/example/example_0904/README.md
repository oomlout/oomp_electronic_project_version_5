<!-- atlas-category:start -->
# I²C · Adafruit Voice Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0904 · e32465

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/README.md) · [Board pattern](../../../board_pattern_audio_codec/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.6606 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0188/README.md) |
| IC3 | WM8960 | 17 → SCL, 18 → SDA | Signal names on the same device | [B28](../../../functional_block_audio_codec_wm8960/example/example_0002/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 3 → SDA, 5 → SCL, S3 → SDA, S5 → SCL | Signal names on the same connector | [B34](../../../functional_block_connector_header_raspberry_pi/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Voice Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
