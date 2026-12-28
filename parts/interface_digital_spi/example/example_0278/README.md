<!-- atlas-category:start -->
# SPI · Micro Mod Processor Board n RF52840

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0278 · a2973c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_board_n_rf52840_micro_mod_processor_board_n_rf52840_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_board_n_rf52840_micro_mod_processor_board_n_rf52840_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 57 → SPI_SCK, 59 → SPI_COPI, 60 → SPI_SCK1/SDIO_CLK, 61 → SPI_CIPO, 62 → SPI_COPI1/SDIO_CMD, 64 → SPI_CIPO1/SDIO_DATA0 | Signal names on the same connector | [B10](../../../functional_block_connector_card_edge/example/example_0005/README.md) |
| U1 | W25QXX128MBIT-6X5 | 2 → SPI_CIPO1/SDIO_DATA0, 5 → SPI_COPI1/SDIO_CMD, 6 → SPI_SCK1/SDIO_CLK | Signal names on the same device | [B11](../../../functional_block_memory_flash/example/example_0052/README.md) |
| U2 | MDBT50Q | 11 → SPI_CIPO, 12 → SPI_COPI, 13 → SPI_SCK, 36 → SPI_COPI1/SDIO_CMD, 42 → SPI_SCK1/SDIO_CLK, 43 → SPI_CIPO1/SDIO_DATA0 | Signal names on the same device | [B2](../../../functional_block_controller_module_mdbt50q/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Micro Mod Processor Board n RF52840](summary.svg)](summary.svg)
<!-- atlas-category:end -->
