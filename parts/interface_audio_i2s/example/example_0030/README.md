<!-- atlas-category:start -->
# I²S · Tapestry

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0030 · f1cf7e

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0049/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76.2 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| TP2 | I2S TP | 3 → BCLK, 4 → LRCK | Signal names on the same connector | [B90](../../../functional_block_test_contact/example/example_1151/README.md) |
| U1 | ATSAMS70NXXA-AN | 11 → BCLK, 12 → LRCK | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsams70nxxaan/example/example_0002/README.md) |
| U2 | AK4618VQSFE-PACKAGE | 1 → LRCK, 48 → BCLK | Signal names on the same device | [B1](../../../functional_block_audio_codec_ak4618/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Tapestry](summary.svg)](summary.svg)
<!-- atlas-category:end -->
