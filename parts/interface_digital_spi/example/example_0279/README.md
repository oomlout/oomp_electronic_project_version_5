<!-- atlas-category:start -->
# SPI · Adafruit Feather ESP32 S2rse TFT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0279 · a2d62c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_s2_reverse_tft_feather_pcb_adafruit_feather_esp32_s2rse_tft_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DISP1 | DISP_LCD_GENERIC_SPI_1.14IN_240X135_WRAPUNDER | 3 → MOSI, 4 → SCK | Signal names on the same device | [B8](../../../functional_block_display_panel/example/example_0030/README.md) |
| JP1 | HEADER-1X16_MIN | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B25](../../../functional_block_connector_header/example/example_0792/README.md) |
| U1 | ESP32-S2-MODULE_MINI | 31 → MOSI, 32 → SCK, 33 → MISO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0020/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Feather ESP32 S2rse TFT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
