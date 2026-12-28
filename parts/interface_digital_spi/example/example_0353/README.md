<!-- atlas-category:start -->
# SPI · Adafruit 1.9in 320x170 Color IPS TFT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0353 · c5c867

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_9in_320x170_color_ips_tft_pcb_adafruit_1_9in_320x170_color_ips_tft_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0030/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_9in_320x170_color_ips_tft_pcb_adafruit_1_9in_320x170_color_ips_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 57.15 × 36.83 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X1176MIL | 4 → SCK, 5 → MISO, 6 → MOSI | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0744/README.md) |
| Q2 | MICROSD | 3 → MOSI_3V, 5 → SCK_3V, 7 → MISO | Signal names on the same device | [B8](../../../functional_block_memory_removable/example/example_0015/README.md) |
| TFT1 | DISP_LCD_ST7789_1.9IN | 7 → SCK_3V, 10 → MOSI_3V, 19 → MISO | Signal names on the same device | [B3](../../../functional_block_display_panel_st7789/example/example_0004/README.md) |
| U1 | 74HC4050PWR | 4 → SCK_3V, 5 → SCK, 11 → MOSI, 12 → MOSI_3V | Signal names on the same device | [B7](../../../functional_block_level_translation_integrated_74hc4050/example/example_0024/README.md) |
| X1 | EYE_SPI_DISPLAY_FLIP | 4 → SCK, 5 → MOSI, 6 → MISO | Signal names on the same connector | [B5](../../../functional_block_connector_fpc_eyespi/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 1.9in 320x170 Color IPS TFT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
