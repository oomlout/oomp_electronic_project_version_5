<!-- atlas-category:start -->
# SPI · Adafruit Hallowing M0 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0139 · 4d8396

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_hallowing_m0_pcb_adafruit_hallowing_m0_express_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_hallowing_m0_pcb_adafruit_hallowing_m0_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8001 × 60.0968 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| MS1 | FEATHERWING_SMTDUALNOHOLES | 11 → SCK, 12 → MOSI, 13 → MISO, 11' → SCK, 12' → MOSI, 13' → MISO | Signal names on the same connector | [B38](../../../functional_block_connector_header_feather/example/example_0007/README.md) |
| TFT0 | DISP_LCD_ST7735_1.44IN | 8 → MOSI, 9 → SCK | Signal names on the same device | [B8](../../../functional_block_display_panel_st7735144/example/example_0001/README.md) |
| U$4 | ATSAMD21G18_QFN | 37 → MOSI, 38 → SCK, 48 → MISO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21g18qfn/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Hallowing M0 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
