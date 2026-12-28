<!-- atlas-category:start -->
# SPI · Adafruit Music Maker MP3 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0078 · 307847

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_music_maker_mp3_shield_pcb_adafruit_music_maker_mp3_shield_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_music_maker_mp3_shield_pcb_adafruit_music_maker_mp3_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | 2908-05WB-M6 | 3 → MOSI_3V, 5 → SCLK_3V, 7 → MISO | Signal names on the same device | [B51](../../../functional_block_memory_removable/example/example_0012/README.md) |
| U1 | VS1053B | 28 → SCLK_3V, 29 → MOSI_3V, 30 → MISO | Signal names on the same device | [B1](../../../functional_block_audio_codec_vs1053b/example/example_0001/README.md) |
| U5 | 74HC4050D | 9 → SCLK_5V, 10 → SCLK_3V, 11 → MOSI_5V, 12 → MOSI_3V | Signal names on the same device | [B50](../../../functional_block_level_translation_integrated_74hc4050/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Music Maker MP3 Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
