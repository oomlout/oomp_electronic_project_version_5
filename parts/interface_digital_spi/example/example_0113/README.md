<!-- atlas-category:start -->
# SPI · Adafruit 96x64 RGB OLED Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0113 · 41b8e9

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_96x64_rgb_oled_breakout_pcb_adafruit_96x64_rgb_oled_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_96x64_rgb_oled_breakout_pcb_adafruit_96x64_rgb_oled_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 29.21 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | MICROSD | 3 → MOSI_3.3, 5 → SCK_3.3 | Signal names on the same device | [B7](../../../functional_block_memory_removable/example/example_0017/README.md) |
| JP2 | HEADER-1X10THICKER | 3 → MOSI_5V, 4 → SCK_5V | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_0374/README.md) |
| LCD1 | UG-9664HDDAG01 | 13 → SCK_3.3, 14 → MOSI_3.3 | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0006/README.md) |
| U2 | 74HC4050 | 6 → SCK_3.3, 7 → SCK_5V, 9 → MOSI_5V, 10 → MOSI_3.3 | Signal names on the same device | [B6](../../../functional_block_level_translation_integrated_74hc4050/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 96x64 RGB OLED Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
