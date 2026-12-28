<!-- atlas-category:start -->
# I²S · wavtrigger

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Audio](../../../interface_audio/README.md) / [I²S](../../README.md)

interface_audio_i2s · example_0015 · 68b822

Bit clock and word select frame digital audio. Check the data pin and clock source.

[Board overview](../../../oomp_project_github_sparkfun_wav_trigger_wavtrigger_current/README.md) · [Board pattern](../../../board_pattern_audio_playback/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wav_trigger_wavtrigger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | STM32F405RG | 33 → I2S_LRCK, 34 → I2S_BCLK | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_stm32f405rg/example/example_0001/README.md) |
| U5 | PCM5100 | 13 → I2S_BCLK, 15 → I2S_LRCK | Signal names on the same device | [B78](../../../functional_block_audio_dac_pcm5100/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²S on wavtrigger](summary.svg)](summary.svg)
<!-- atlas-category:end -->
