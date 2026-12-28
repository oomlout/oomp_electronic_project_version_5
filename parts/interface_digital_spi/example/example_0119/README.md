<!-- atlas-category:start -->
# SPI · Adafruit Color Newxie TFT Display

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0119 · 44c9bf

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_color_newxie_tft_display_pcb_adafruit_color_newxie_tft_display_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_color_newxie_tft_display_pcb_adafruit_color_newxie_tft_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.526 × 41.91 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DISP2 | DISP_LCD_GENERIC_SPI_NOLEDA_1.14_240X135_FPC | 5 → MOSI_3V, 6 → SCK_3V | Signal names on the same device | [B3](../../../functional_block_display_panel_tft/example/example_0002/README.md) |
| JP2 | 2x7 RA | 5 → SCK, 6 → SCK, 7 → MOSI, 8 → MOSI | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_0392/README.md) |
| U3 | 74HC4050D | 4 → SCK_3V, 5 → SCK, 6 → MOSI_3V, 7 → MOSI | Signal names on the same device | [B6](../../../functional_block_level_translation_integrated_74hc4050/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Color Newxie TFT Display](summary.svg)](summary.svg)
<!-- atlas-category:end -->
