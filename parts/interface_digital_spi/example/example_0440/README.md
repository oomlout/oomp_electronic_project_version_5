<!-- atlas-category:start -->
# SPI · Micro Mod Ethernet Function Board W5500

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0440 · fa03be

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_function_ethernet_w5500_micro_mod_ethernet_function_board_w5500_current/README.md) · [Board pattern](../../../board_pattern_interface_ethernet/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_function_ethernet_w5500_micro_mod_ethernet_function_board_w5500_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38 × 65 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | MICROMOD_STANDARD | 3 → SPI_SCK, 5 → SPI_COPI, 7 → SPI_CIPO | Signal names on the same connector | [B50](../../../functional_block_connector_card_edge/example/example_0008/README.md) |
| U3 | W5500 | 33 → SPI_SCK, 34 → SPI_CIPO, 35 → SPI_COPI | Signal names on the same device | [B1](../../../functional_block_communication_ethernet_w5500/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Micro Mod Ethernet Function Board W5500](summary.svg)](summary.svg)
<!-- atlas-category:end -->
