<!-- atlas-category:start -->
# SPI · Spark Fun MP3 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0142 · 4eaf0d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | VS1053 | 28 → SCK, 29 → MOSI, 30 → MISO | Signal names on the same device | [B2](../../../functional_block_audio_codec_vs1053/example/example_0004/README.md) |
| U6 | USD-SOCKET | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same device | [B24](../../../functional_block_memory_removable/example/example_0072/README.md) |
| U7 | 74HC4050 LVL CONVERTER | 2 → MOSI, 6 → SCK | Signal names on the same device | [B23](../../../functional_block_level_translation_integrated_74hc4050/example/example_0036/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun MP3 Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
