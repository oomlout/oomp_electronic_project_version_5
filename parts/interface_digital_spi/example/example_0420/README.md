<!-- atlas-category:start -->
# SPI · 1.8 Inch TFT Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0420 · f23141

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_8_inch_tft_breakout_pcb_1_8_inch_tft_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout/example/example_0024/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_8_inch_tft_breakout_pcb_1_8_inch_tft_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 55.88 × 34.29 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | 4050D | 2 → SCK, 3 → SCK_5V, 4 → MOSI, 5 → MOSI_5V | Signal names on the same device | [B5](../../../functional_block_level_translation_integrated_4050/example/example_0003/README.md) |
| Q2 | MICROSD | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same device | [B6](../../../functional_block_memory_removable/example/example_0054/README.md) |
| U$1 | JD-T1800 | 8 → MOSI, 9 → SCK | Signal names on the same device | [B2](../../../functional_block_display_panel/example/example_0048/README.md) |
| U$2 | PINHD-1X10 | 2 → MISO, 3 → SCK_5V, 4 → MOSI_5V | Signal names on the same connector | [B4](../../../functional_block_connector_header/example/example_1216/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on 1.8 Inch TFT Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
