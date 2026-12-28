<!-- atlas-category:start -->
# SPI · Adafruit Pi TFT+ 2.8in

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0059 · 2221fd

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_tft_plus_2_8_pcb_adafruit_pi_tft_2_8in_current/README.md) · [Board pattern](../../../board_pattern_display_shield_raspberry_pi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_tft_plus_2_8_pcb_adafruit_pi_tft_2_8in_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 56.007 × 84.963 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | PINHD-2X20_SMT | 19 → MOSI_3V, 21 → MISO, 23 → SCLK_3V | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_0179/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_SHIELD_NODIM | 19 → MOSI_3V, 21 → MISO, 23 → SCLK_3V | Signal names on the same connector | [B20](../../../functional_block_connector_raspberry_pi/example/example_0002/README.md) |
| U$2 | DISP_LCD_240X320_50PIN_2.8IN | 33 → MISO, 34 → MOSI, 37 → SCLK | Signal names on the same device | [B4](../../../functional_block_display_panel/example/example_0007/README.md) |
| U2 | STMPE811 | 3 → MISO, 4 → SCLK, 7 → MOSI | Signal names on the same device | [B25](../../../functional_block_input_touch/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Pi TFT+ 2.8in](summary.svg)](summary.svg)
<!-- atlas-category:end -->
