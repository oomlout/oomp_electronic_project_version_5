<!-- atlas-category:start -->
# SPI · Adafruit Mini TFT Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0003 · 00503b

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mini_tft_with_joystick_featherwing_pcb_adafruit_mini_tft_wing_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mini_tft_with_joystick_featherwing_pcb_adafruit_mini_tft_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| MS1 | FEATHERWING | 11 → SCK, 12 → MOSI | Signal names on the same connector | [B12](../../../functional_block_connector_header_feather/example/example_0001/README.md) |
| U$2 | DISP_LCD_0.9IN_160X80 | 8 → MOSI, 9 → SCK | Signal names on the same device | [B1](../../../functional_block_display_panel_spi_tft_160x80/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Mini TFT Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
