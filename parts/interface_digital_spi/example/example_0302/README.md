<!-- atlas-category:start -->
# SPI · Spectacle Director Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0302 · ac050a

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/README.md) · [Board pattern](../../../board_pattern_controller_audio/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 55.88 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | ATSAMD21G-A | 19 → SPI_MOSI, 20 → SPI_SCK, 21 → SPI_MISO | Signal names on the same device | [B12](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0007/README.md) |
| U4 | W25Q32FV | 2 → SPI_MISO, 5 → SPI_MOSI, 6 → SPI_SCK | Signal names on the same device | [B23](../../../functional_block_memory_flash/example/example_0055/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spectacle Director Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
