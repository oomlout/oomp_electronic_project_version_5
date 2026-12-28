<!-- atlas-category:start -->
# SPI · LCD TFT Breakout 1in8 128x160

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0230 · 82a1da

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_lcd_tft_breakout_1in8_128x160_lcd_tft_breakout_1in8_128x160_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0024/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lcd_tft_breakout_1in8_128x160_lcd_tft_breakout_1in8_128x160_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICRO-SD_CARD_SOCKETTINY | 3 → MOSI, 5 → SCLK, 7 → MISO | Signal names on the same connector | [B9](../../../functional_block_memory_removable/example/example_0082/README.md) |
| J2 | CONN_10NO_SILK_PTH_FEMALE | 4 → SCLK_IN, 5 → MOSI_IN, 6 → MISO_IN | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_2201/README.md) |
| U1 | KWH018ST14-F01_4WSPI-BOTTOM | P$25 → MOSI, P$28 → SCLK | Signal names on the same device | [B3](../../../functional_block_display_panel_tft/example/example_0007/README.md) |
| U2 | TXB0108DQSR | 1 → SCLK, 2 → MOSI, 3 → MISO, 18 → MISO_IN, 19 → MOSI_IN, 20 → SCLK_IN | Signal names on the same device | [B8](../../../functional_block_level_translation_integrated_txb0108/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on LCD TFT Breakout 1in8 128x160](summary.svg)](summary.svg)
<!-- atlas-category:end -->
