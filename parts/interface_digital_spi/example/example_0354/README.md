<!-- atlas-category:start -->
# SPI · Gram Piano

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0354 · c5c9af

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_gram_piano_gram_piano_current/README.md) · [Board pattern](../../../board_pattern_audio_piano/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gram_piano_gram_piano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 170.18 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B17](../../../functional_block_programming_isp/example/example_0026/README.md) |
| U3 | ATMEGA328P_PDIP_EZ | 17 → MOSI, 18 → MISO, 19 → SCK | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atmega328/example/example_0036/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Gram Piano](summary.svg)](summary.svg)
<!-- atlas-category:end -->
