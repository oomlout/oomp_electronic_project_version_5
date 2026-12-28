<!-- atlas-category:start -->
# SPI · Adafruit tfttouchshield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0418 · f142cf

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 70.358 × 54.356 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U$2 | DISP_LCD_1.28IN_240X320_50PIN | 33 → MISO, 34 → MOSI_3V, 37 → SCLK_3V | Signal names on the same device | [B3](../../../functional_block_display_panel/example/example_0047/README.md) |
| U$3 | MICROSD | 3 → MOSI_3V, 5 → SCLK_3V, 7 → MISO | Signal names on the same device | [B18](../../../functional_block_memory_removable/example/example_0053/README.md) |
| U2 | STMPE610 | 3 → MISO, 4 → SCLK_3V, 7 → MOSI_3V | Signal names on the same device | [B16](../../../functional_block_input_touch_stmpe610/example/example_0005/README.md) |
| U3 | 74HC4050 | 2 → SCLK_3V, 3 → SCLK_5V, 11 → MOSI_5V, 12 → MOSI_3V | Signal names on the same device | [B17](../../../functional_block_level_translation_integrated_74hc4050/example/example_0033/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit tfttouchshield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
