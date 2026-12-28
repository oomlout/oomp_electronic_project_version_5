<!-- atlas-category:start -->
# SPI · Adafruit 1.3in 240x240 IPS TFT EYESPI

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0148 · 4fae52

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_3_inch_240x240_tft_pcb_adafruit_1_3in_240x240_ips_tft_eyespi_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_3_inch_240x240_tft_pcb_adafruit_1_3in_240x240_ips_tft_eyespi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DISPLAY1 | DISP_LCD_ST7789_1.3IN | 9 → SCK_3V, 12 → MOSI_3V | Signal names on the same device | [B3](../../../functional_block_display_panel_st7789/example/example_0001/README.md) |
| JP1 | HEADER-1X1176MIL | 4 → SCK, 5 → MISO, 6 → MOSI | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0337/README.md) |
| U1 | 74HC4050 | 6 → SCK_3V, 7 → SCK, 9 → MOSI, 10 → MOSI_3V | Signal names on the same device | [B7](../../../functional_block_level_translation_integrated_74hc4050/example/example_0010/README.md) |
| X1 | EYE_SPI_DISPLAY_FLIP | 4 → SCK, 5 → MOSI, 6 → MISO | Signal names on the same connector | [B5](../../../functional_block_connector_fpc_eyespi/example/example_0005/README.md) |
| X2 | MicroSD | 3 → MOSI_3V, 5 → SCK_3V, 7 → MISO | Signal names on the same connector | [B8](../../../functional_block_memory_removable/example/example_0036/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 1.3in 240x240 IPS TFT EYESPI](summary.svg)](summary.svg)
<!-- atlas-category:end -->
