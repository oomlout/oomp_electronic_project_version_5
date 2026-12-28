<!-- atlas-category:start -->
# SPI · Adafruit Pi TFT 2.8inch Resistive PCB

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0196 · 6d2da6

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_tft_2_8_inch_display_pcb_adafruit_pi_tft_2_8inch_resistive_pcb_current/README.md) · [Board pattern](../../../board_pattern_display_shield_raspberry_pi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_tft_2_8_inch_display_pcb_adafruit_pi_tft_2_8inch_resistive_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 56 × 85 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-2X13 | 19 → MOSI_3V, 21 → MISO, 23 → SCLK_3V | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0539/README.md) |
| U$2 | DISP_LCD_1.28IN_240X320_50PIN | 33 → MISO, 34 → MOSI, 37 → SCLK | Signal names on the same device | [B3](../../../functional_block_display_panel/example/example_0021/README.md) |
| U$3 | RASPBERRYPI_B_MODELB_V2 | 19 → MOSI_3V, 21 → MISO, 23 → SCLK_3V | Signal names on the same connector | [B14](../../../functional_block_connector_raspberry_pi/example/example_0005/README.md) |
| U2 | STMPE610 | P$3 → MISO, P$4 → SCLK, P$7 → MOSI | Signal names on the same device | [B19](../../../functional_block_input_touch/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Pi TFT 2.8inch Resistive PCB](summary.svg)](summary.svg)
<!-- atlas-category:end -->
