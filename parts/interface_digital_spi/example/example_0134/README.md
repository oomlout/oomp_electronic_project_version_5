<!-- atlas-category:start -->
# SPI · Adafruit 1.54inch 240x240

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0134 · 4c38ed

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_54_inch_240x240_tft_pcb_adafruit_1_54inch_240x240_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_54_inch_240x240_tft_pcb_adafruit_1_54inch_240x240_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.815 × 41.91 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X1276MIL | 4 → SCK, 5 → MISO, 6 → MOSI | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0049/README.md) |
| Q2 | MICROSD | 3 → MOSI_3V, 5 → SCK_3V, 7 → MISO | Signal names on the same device | [B9](../../../functional_block_memory_removable/example/example_0015/README.md) |
| TFT1 | DISP_TFT_1.54IN_240X240_22P | 17 → SCK_3V, 21 → MOSI_3V | Signal names on the same device | [B3](../../../functional_block_display_panel_tft/example/example_0003/README.md) |
| U1 | 74HC4050PWR | 4 → SCK_3V, 5 → SCK, 11 → MOSI, 12 → MOSI_3V | Signal names on the same device | [B8](../../../functional_block_level_translation_integrated_74hc4050/example/example_0024/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 1.54inch 240x240](summary.svg)](summary.svg)
<!-- atlas-category:end -->
