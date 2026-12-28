<!-- atlas-category:start -->
# SPI · Adafruit 1.47in 320x172 Round Rectangle TFT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0330 · b8ff7a

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_47in_320x172_round_rectangle_tft_pcb_adafruit_1_47in_320x172_round_rectangle_tft_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0028/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_47in_320x172_round_rectangle_tft_pcb_adafruit_1_47in_320x172_round_rectangle_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 36.83 × 30.48 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DISP1 | DISP_LCD_GENERIC_SPI_1.47IN_172X320_12P_WRAPUNDER | 9 → SCK_3V, 10 → MOSI_3V | Signal names on the same device | [B3](../../../functional_block_display_panel/example/example_0035/README.md) |
| JP1 | HEADER-1X1176MIL | 4 → SCK, 5 → MISO, 6 → MOSI | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_0744/README.md) |
| Q2 | MICROSD | 3 → MOSI_3V, 5 → SCK_3V, 7 → MISO | Signal names on the same device | [B10](../../../functional_block_memory_removable/example/example_0015/README.md) |
| U1 | 74HC4050PWR | 4 → SCK_3V, 5 → SCK, 11 → MOSI, 12 → MOSI_3V | Signal names on the same device | [B9](../../../functional_block_level_translation_integrated_74hc4050/example/example_0024/README.md) |
| X1 | EYE_SPI_DISPLAY_FLIP | 4 → SCK, 5 → MOSI, 6 → MISO | Signal names on the same connector | [B7](../../../functional_block_connector_fpc_eyespi/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 1.47in 320x172 Round Rectangle TFT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
