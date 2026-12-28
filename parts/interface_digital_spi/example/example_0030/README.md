<!-- atlas-category:start -->
# SPI · Adafruit 1.14 inch 240x135 Color TFT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0030 · 142eff

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_14_inch_240x135_tft_pcb_adafruit_1_14_inch_240x135_color_tft_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_14_inch_240x135_tft_pcb_adafruit_1_14_inch_240x135_color_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 31.75 × 27.813 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | MICROSD | 3 → MOSI_3V, 5 → SCK_3V, 7 → MISO_3V | Signal names on the same device | [B7](../../../functional_block_memory_removable/example/example_0006/README.md) |
| DISP1 | DISP_LCD_GENERIC_SPI_1.14IN_240X135_WRAPUNDER | 3 → MOSI_3V, 4 → SCK_3V | Signal names on the same device | [B3](../../../functional_block_display_panel/example/example_0003/README.md) |
| JP1 | HEADER-1X11 | 4 → SCK, 5 → MISO_3V, 6 → MOSI | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_0111/README.md) |
| U3 | 74HC4050D | 4 → SCK_3V, 5 → SCK, 6 → MOSI_3V, 7 → MOSI | Signal names on the same device | [B6](../../../functional_block_level_translation_integrated_74hc4050/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 1.14 inch 240x135 Color TFT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
