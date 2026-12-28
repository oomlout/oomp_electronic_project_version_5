<!-- atlas-category:start -->
# SPI · Machine Learning MM Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0357 · c7b93c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 52.07 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | microSD | SCLK → SPI_SCK, DI/CMD → SPI_COPI, DO/DAT0 → SPI_CIPO | Signal names on the same connector | [B34](../../../functional_block_memory_removable/example/example_0095/README.md) |
| J4 | MICROMOD-2222-C | 50 → I2S_SCK/PDM_CLK, 57 → SPI_SCK, 59 → SPI_COPI, 61 → SPI_CIPO | Signal names on the same connector | [B32](../../../functional_block_connector_socket_micromod/example/example_0010/README.md) |
| J5 | SPI | 1 → SPI_SCK, 2 → SPI_COPI, 3 → SPI_CIPO | Signal names on the same connector | [B29](../../../functional_block_connector_header/example/example_2661/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Machine Learning MM Carrier](summary.svg)](summary.svg)
<!-- atlas-category:end -->
