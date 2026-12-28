<!-- atlas-category:start -->
# SPI · Mr Roboto

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0336 · bda88a

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/README.md) · [Board pattern](../../../board_pattern_display_controller_lcd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 60.96 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | ATmega328 | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0035/README.md) |
| U3 | LCD-8x2 | 4 → SCK, 6 → MISO, 11 → MOSI | Signal names on the same device | [B6](../../../functional_block_display_panel/example/example_0056/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Mr Roboto](summary.svg)](summary.svg)
<!-- atlas-category:end -->
