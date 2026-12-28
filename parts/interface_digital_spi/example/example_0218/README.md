<!-- atlas-category:start -->
# SPI · Lily Pad MP3a

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0218 · 7b2a26

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | PROG | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B61](../../../functional_block_programming_debug_port/example/example_0035/README.md) |
| U1 | ATMEGA328 | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_atmega328/example/example_0030/README.md) |
| U4 | VS1053 | 28 → SCK, 29 → MOSI, 30 → MISO | Signal names on the same device | [B41](../../../functional_block_audio_codec_vs1053/example/example_0005/README.md) |
| U7 | USD-SOCKET | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same device | [B54](../../../functional_block_memory_removable/example/example_0072/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Lily Pad MP3a](summary.svg)](summary.svg)
<!-- atlas-category:end -->
