<!-- atlas-category:start -->
# SPI · Adafruit 2.4in TFT Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0391 · e177d4

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52.578 × 64.77 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| MS2 | FEATHERWING_SMTDUAL | 11 → SCLK, 12 → MOSI, 13 → MISO, 11' → SCLK, 12' → MOSI, 13' → MISO | Signal names on the same connector | [B20](../../../functional_block_connector_feather/example/example_0029/README.md) |
| U$10 | DISP_LCD_240X320_50PIN-2.4IN | 33 → MISO, 34 → MOSI, 37 → SCLK | Signal names on the same device | [B6](../../../functional_block_display_panel/example/example_0043/README.md) |
| X2 | MicroSD | 3 → MOSI, 5 → SCLK, 7 → MISO | Signal names on the same connector | [B24](../../../functional_block_memory_removable/example/example_0049/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 2.4in TFT Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
