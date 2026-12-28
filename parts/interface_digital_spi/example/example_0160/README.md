<!-- atlas-category:start -->
# SPI · Adafruit Pi Mini TFT 240x240

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0160 · 5771f0

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mini_pi_tft_240x135_tft_pcb_adafruit_pi_mini_tft_240x240_current/README.md) · [Board pattern](../../../board_pattern_display_shield_raspberry_pi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mini_pi_tft_240x135_tft_pcb_adafruit_pi_mini_tft_240x240_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 30.734 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DISPLAY1 | DISP_LCD_ST7789_1.3IN | 9 → SCLK, 12 → MOSI | Signal names on the same device | [B6](../../../functional_block_display_panel_st7789/example/example_0002/README.md) |
| RASPI1 | RASPBERRYPI_2X12_SMT | S19 → MOSI, S21 → MISO, S23 → SCLK | Signal names on the same connector | [B7](../../../functional_block_connector_raspberry_pi/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Pi Mini TFT 240x240](summary.svg)](summary.svg)
<!-- atlas-category:end -->
