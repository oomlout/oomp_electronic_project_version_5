<!-- atlas-category:start -->
# I²S · Adafruit Speaker Bonnet Original

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0017 · 6f5c5e

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_adafruit_adafruit_stereo_speaker_bonnet_pcb_adafruit_speaker_bonnet_original_current/README.md) · [Board pattern](../../../board_pattern_audio_amplifier/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_stereo_speaker_bonnet_pcb_adafruit_speaker_bonnet_original_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 7 → BCLK, 23 → LRCLK | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0767/README.md) |
| LEFT0 | MAX98357A | 14 → LRCLK, 16 → BCLK | Signal names on the same device | [B1](../../../functional_block_audio_amplifier_max98357a/example/example_0001/README.md) |
| RIGHT0 | MAX98357A | 14 → LRCLK, 16 → BCLK | Signal names on the same device | [B2](../../../functional_block_audio_amplifier_max98357a/example/example_0003/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNETNODIM | 12 → BCLK, 35 → LRCLK | Signal names on the same connector | [B10](../../../functional_block_connector_header_raspberry_pi/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Adafruit Speaker Bonnet Original](summary.svg)](summary.svg)
<!-- atlas-category:end -->
