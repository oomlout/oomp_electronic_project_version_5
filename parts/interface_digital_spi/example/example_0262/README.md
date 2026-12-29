<!-- atlas-category:start -->
# SPI · Adafruit EZ SFX with Amp

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0262 · 95f0d6

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_amp_current/README.md) · [Board pattern](../../../board_pattern_audio_amplifier/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_amp_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 |  MX25L1606 | 2 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same device | [B27](../../../functional_block_memory_flash_spi/example/example_0002/README.md) |
| U2 | VS1000 | 23 → SCK, 24 → MISO, 25 → MOSI | Signal names on the same device | [B1](../../../functional_block_audio_decoder_vs1000/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit EZ SFX with Amp](summary.svg)](summary.svg)
<!-- atlas-category:end -->
