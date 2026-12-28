<!-- atlas-category:start -->
# I²S · Adafruit Voice Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0028 · e32465

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/README.md) · [Board pattern](../../../board_pattern_audio_codec/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.6606 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | WM8960 | 12 → I2S_BCLK, 13 → I2S_LRCLK, 15 → I2S_LRCLK | Signal names on the same device | [B28](../../../functional_block_audio_codec_wm8960/example/example_0002/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 12 → I2S_BCLK, 35 → I2S_LRCLK, S12 → I2S_BCLK, S35 → I2S_LRCLK | Signal names on the same connector | [B34](../../../functional_block_connector_header_raspberry_pi/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Adafruit Voice Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
