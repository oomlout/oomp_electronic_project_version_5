<!-- atlas-category:start -->
# SPI · Adafruit 2.0 inch 240x320 IPS TFT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0033 · 15d860

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_0_inch_240x320_tft_pcb_adafruit_2_0_inch_240x320_ips_tft_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_0_inch_240x320_tft_pcb_adafruit_2_0_inch_240x320_ips_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 59.055 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | MICROSD | 3 → MOSI_3V, 5 → SCLK_3V, 7 → MISO | Signal names on the same device | [B9](../../../functional_block_memory_removable/example/example_0002/README.md) |
| DISP1 | DISP_LCD_GENERIC_SPI_2.0IN_240X320 | 9 → SCLK_3V, 10 → MOSI_3V | Signal names on the same device | [B3](../../../functional_block_display_panel/example/example_0004/README.md) |
| JP1 | HEADER-1X1176MIL | 6 → MOSI_5V, 7 → MISO, 8 → SCLK_5V | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0118/README.md) |
| U3 | 74HC4050D | 2 → SCLK_3V, 3 → SCLK_5V, 4 → MOSI_3V, 5 → MOSI_5V | Signal names on the same device | [B8](../../../functional_block_level_translation_integrated_74hc4050/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 2.0 inch 240x320 IPS TFT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
