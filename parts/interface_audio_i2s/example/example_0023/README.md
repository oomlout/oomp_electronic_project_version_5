<!-- atlas-category:start -->
# I²S · Adafruit Speaker Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0023 · 9e0caa

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_adafruit_adafruit_stereo_speaker_bonnet_pcb_adafruit_speaker_bonnet_current/README.md) · [Board pattern](../../../board_pattern_audio_amplifier/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_stereo_speaker_bonnet_pcb_adafruit_speaker_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 31 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 7 → BCLK, 23 → LRCLK | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0767/README.md) |
| LEFT0 | MAX98357A | 14 → LRCLK, 16 → BCLK | Signal names on the same device | [B1](../../../functional_block_audio_amplifier_max98357a/example/example_0002/README.md) |
| RIGHT0 | MAX98357A | 14 → LRCLK, 16 → BCLK | Signal names on the same device | [B2](../../../functional_block_audio_amplifier_max98357a/example/example_0003/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 12 → BCLK, 35 → LRCLK, S12 → BCLK, S35 → LRCLK | Signal names on the same connector | [B11](../../../functional_block_connector_header_raspberry_pi/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Adafruit Speaker Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->
