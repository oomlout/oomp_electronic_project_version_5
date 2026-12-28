<!-- atlas-category:start -->
# SPI · Micro Mod Artemis Processor Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0125 · 484015

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_artemis_processor_micro_mod_artemis_processor_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_artemis_processor_micro_mod_artemis_processor_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 57 → SPI_SCK, 59 → SPI_COPI, 60 → SPI_SCK1/QSPI_SCK, 61 → SPI_CIPO, 62 → SPI_COPI1/QSPI_~{CS}, 64 → SPI_CIPO1/QSPI0 | Signal names on the same connector | [B22](../../../functional_block_connector_card_edge/example/example_0002/README.md) |
| U1 | ARTEMIS_MODULESMD | D7 → SPI_COPI1/QSPI_~{CS}, D38 → SPI_COPI, ~D5 → SPI_SCK1/QSPI_SCK, ~D6 → SPI_CIPO1/QSPI0, ~D22 → SPI_CIPO1/QSPI0, ~D24 → SPI_SCK1/QSPI_SCK, ~D42 → SPI_SCK, ~D43 → SPI_CIPO | Signal names on the same device | [B2](../../../functional_block_controller_module_artemis/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Micro Mod Artemis Processor Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
