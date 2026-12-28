<!-- atlas-category:start -->
# SPI · Lumi Drive

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0039 · 16af89

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 33.02 × 57.023 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | ATSAMD21G-A | 13 → SPI_MOSI, 14 → SPI_SCK, 23 → SPI_MISO, 27 → LED_MOSI, 28 → LED_SCK | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0001/README.md) |
| U4 | W25Q32FV | 2 → SPI_MISO, 5 → SPI_MOSI, 6 → SPI_SCK | Signal names on the same device | [B21](../../../functional_block_memory_flash/example/example_0045/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Lumi Drive](summary.svg)](summary.svg)
<!-- atlas-category:end -->
