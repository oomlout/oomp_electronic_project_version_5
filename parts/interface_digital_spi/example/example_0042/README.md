<!-- atlas-category:start -->
# SPI · Adafruit EYESPI 2.0 Inch 240x320 IPS TFT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0042 · 179d29

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_0_inch_240x320_tft_pcb_adafruit_eyespi_2_0_inch_240x320_ips_tft_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_0_inch_240x320_tft_pcb_adafruit_eyespi_2_0_inch_240x320_ips_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 59.055 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DISP1 | DISP_LCD_GENERIC_SPI_2.0IN_240X320 | 9 → SCLK_3V, 10 → MOSI_3V | Signal names on the same device | [B3](../../../functional_block_display_panel/example/example_0005/README.md) |
| JP1 | HEADER-1X1176MIL | 6 → MOSI_5V, 7 → MISO, 8 → SCLK_5V | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_0128/README.md) |
| U3 | 74HC4050D | 2 → SCLK_3V, 3 → SCLK_5V, 4 → MOSI_3V, 5 → MOSI_5V | Signal names on the same device | [B9](../../../functional_block_level_translation_integrated_74hc4050/example/example_0005/README.md) |
| X1 | MICROSD | 3 → MOSI_3V, 5 → SCLK_3V, 7 → MISO | Signal names on the same connector | [B10](../../../functional_block_memory_removable/example/example_0020/README.md) |
| X2 | EYE_SPI_DISPLAY_FLIP | 4 → SCLK_5V, 5 → MOSI_5V, 6 → MISO | Signal names on the same connector | [B7](../../../functional_block_connector_fpc_eyespi/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit EYESPI 2.0 Inch 240x320 IPS TFT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
