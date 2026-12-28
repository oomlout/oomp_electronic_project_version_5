<!-- atlas-category:start -->
# SPI · Adafruit TFT 2.8in Resistive Touchshield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0172 · 5e9daf

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 70.358 × 54.356 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| TFT1 | DISP_LCD_240X320_50PIN_2.8IN | 33 → MISO, 34 → MOSI_3V, 37 → SCLK_3V | Signal names on the same device | [B4](../../../functional_block_display_panel/example/example_0020/README.md) |
| U3 | 74HC4050 | 2 → SCLK_3V, 3 → SCLK_5V, 11 → MOSI_5V, 12 → MOSI_3V | Signal names on the same device | [B35](../../../functional_block_level_translation_integrated_74hc4050/example/example_0016/README.md) |
| X1 | MicroSD | 3 → MOSI_3V, 5 → SCLK_3V, 7 → MISO | Signal names on the same connector | [B36](../../../functional_block_memory_removable/example/example_0025/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit TFT 2.8in Resistive Touchshield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
