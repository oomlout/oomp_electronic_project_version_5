<!-- atlas-category:start -->
# SPI · Micro Mod Datalogging Carrier Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0009 · 0833c8

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 60.96 × 40.64 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | microSD | SCLK → SPI_SCK, DI/CMD → SPI_COPI, DO/DAT0 → SPI_CIPO | Signal names on the same connector | [B43](../../../functional_block_memory_removable/example/example_0059/README.md) |
| J12 | SPI | 2 → SPI_SCK, 3 → SPI_COPI, 4 → SPI_CIPO | Signal names on the same connector | [B38](../../../functional_block_connector_header/example/example_1352/README.md) |
| J6 | MICROMOD-2222-C | 57 → SPI_SCK, 59 → SPI_COPI, 61 → SPI_CIPO | Signal names on the same connector | [B41](../../../functional_block_connector_socket_micromod/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Micro Mod Datalogging Carrier Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
