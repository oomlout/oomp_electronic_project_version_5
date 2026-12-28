<!-- atlas-category:start -->
# SPI · Adafruit TFT144 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0165 · 5a5393

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_44_tft_breakout_pcb_adafruit_tft144_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_44_tft_breakout_pcb_adafruit_tft144_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 44.45 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | 4050D | 2 → SCK, 3 → SCK_5V, 4 → MOSI, 5 → MOSI_5V | Signal names on the same device | [B5](../../../functional_block_level_translation_integrated_4050/example/example_0003/README.md) |
| JP1 | HEADER-1X1176MIL | 4 → SCK_5V, 5 → MISO, 6 → MOSI_5V | Signal names on the same connector | [B4](../../../functional_block_connector_header/example/example_0464/README.md) |
| Q2 | MICROSD | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same device | [B6](../../../functional_block_memory_removable/example/example_0054/README.md) |
| TFT2 | DISP_LCD_FPC1441609 | 8 → SCK, 9 → MOSI | Signal names on the same device | [B2](../../../functional_block_display_panel/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit TFT144 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
