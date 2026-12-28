<!-- atlas-category:start -->
# SPI · Adafruit 2.13in Tri Color e Ink Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0081 · 322084

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 60.97 × 40.513 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| EINK1 | EINK_EPD0231 | 13 → SCLK, 14 → MOSI | Signal names on the same device | [B2](../../../functional_block_display_eink/example/example_0007/README.md) |
| MS1 | FEATHERWING_SMTDUALNOHOLES | 11 → SCLK, 12 → MOSI, 13 → MISO, 11B → SCLK, 12B → MOSI, 13B → MISO | Signal names on the same connector | [B11](../../../functional_block_connector_feather/example/example_0003/README.md) |
| U4 | 23K640-I/SN | 2 → MISO, 5 → MOSI, 6 → SCLK | Signal names on the same device | [B14](../../../functional_block_memory_sram_spi/example/example_0003/README.md) |
| X1 | MICROSD | 3 → MOSI, 5 → SCLK, 7 → MISO | Signal names on the same connector | [B13](../../../functional_block_memory_removable/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 2.13in Tri Color e Ink Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
