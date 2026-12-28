<!-- atlas-category:start -->
# SPI · Adafruit 1.27 128x96 RGB OLED

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0022 · 11b53a

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 35.56 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | microSD | 3 → MOSI/DATA1, 5 → SCK/DATA0 | Signal names on the same device | [B7](../../../functional_block_memory_removable/example/example_0005/README.md) |
| U1 | UG-2828GDEDF11 | P$17 → SCK/DATA0, P$18 → MOSI/DATA1 | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0001/README.md) |
| U4 | 74HC4050D | 12 → MOSI/DATA1, 15 → SCK/DATA0 | Signal names on the same device | [B6](../../../functional_block_level_translation_integrated_74hc4050/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 1.27 128x96 RGB OLED](summary.svg)](summary.svg)
<!-- atlas-category:end -->
