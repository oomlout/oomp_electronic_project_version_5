<!-- atlas-category:start -->
# SPI · Micro Mod RP2040 Processor Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0206 · 73492a

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 48 → SPI_CIPO/G4, 57 → SPI_SCK/G6, 59 → SPI_COPI/G7, 60 → SPI_SCK1/SDIO_CLK, 61 → SPI_CIPO/G4, 62 → SPI_COPI1/SDIO_CMD, 64 → SPI_CIPO1/SDIO_DAT0, 69 → SPI_COPI/G7, 71 → SPI_SCK/G6 | Signal names on the same connector | [B15](../../../functional_block_connector_card_edge/example/example_0003/README.md) |
| U3 | RP2040 | 15 → SPI_CIPO1/SDIO_DAT0, 17 → SPI_SCK1/SDIO_CLK, 18 → SPI_COPI1/SDIO_CMD, 31 → SPI_CIPO/G4, 34 → SPI_SCK/G6, 35 → SPI_COPI/G7 | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Micro Mod RP2040 Processor Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
