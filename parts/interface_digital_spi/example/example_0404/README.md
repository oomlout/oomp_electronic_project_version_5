<!-- atlas-category:start -->
# SPI · Spark Fun Micro Mod Input and Display Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0404 · eaa3a9

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 57.15 × 82.55 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222-C | 57 → SPI_SCK, 59 → SPI_COPI, 61 → SPI_CIPO | Signal names on the same connector | [B19](../../../functional_block_connector_micromod/example/example_0007/README.md) |
| J2 | MICRO-SD | DI → SPI_COPI, DO → SPI_CIPO, SCLK → SPI_SCK | Signal names on the same connector | [B24](../../../functional_block_memory_removable/example/example_0104/README.md) |
| J5 | 2.4" TFT | 28 → SPI_CIPO, 33 → SPI_SCK, 39 → SPI_COPI | Signal names on the same connector | [B9](../../../functional_block_display_panel_tft/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun Micro Mod Input and Display Carrier](summary.svg)](summary.svg)
<!-- atlas-category:end -->
