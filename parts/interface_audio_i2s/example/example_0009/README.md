<!-- atlas-category:start -->
# I²S · Adafruit MAX98357 Breakout Stereo

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0009 · 4b8b8d

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_stereo_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_stereo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 19.05 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X670MIL | 3 → BCLK, 4 → LRCLK | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0411/README.md) |
| LEFTAMP0 | MAX98357A | 14 → LRCLK, 16 → BCLK | Signal names on the same device | [B5](../../../functional_block_audio_amplifier/example/example_0009/README.md) |
| RIGHTAMP0 | MAX98357A | 14 → LRCLK, 16 → BCLK | Signal names on the same device | [B6](../../../functional_block_audio_amplifier/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on Adafruit MAX98357 Breakout Stereo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
