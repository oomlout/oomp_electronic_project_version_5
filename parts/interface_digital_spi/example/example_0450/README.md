<!-- atlas-category:start -->
# SPI · RPi-Display_Bplus_v10

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0450 · 1c2138

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/README.md) · [Board pattern](../../../board_pattern_display_tft/example/example_0044/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 69.5 × 56 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ADS7846 | 12 → MISO, 14 → MOSI, 16 → SCK | Signal names on the same device | [B3](../../../functional_block_interface_touch/example/example_0004/README.md) |
| LCD0 | MI0283QT-11 | 33 → MISO, 34 → MOSI, 37 → SCK | Signal names on the same device | [B2](../../../functional_block_display_tft/example/example_0004/README.md) |
| RPI0 | RPI | 19 → MOSI, 21 → MISO, 23 → SCK | Signal names on the same connector | [B1](../../../functional_block_connector_raspberry_pi/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on RPi-Display_Bplus_v10](summary.svg)](summary.svg)
<!-- atlas-category:end -->
