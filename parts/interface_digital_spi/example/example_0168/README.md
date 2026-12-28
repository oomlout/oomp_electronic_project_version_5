<!-- atlas-category:start -->
# SPI · Adafruit 2.7in Tri Color e Ink Display

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0168 · 5c5bfd

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_7in_tri_color_e_ink_display_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_7in_tri_color_e_ink_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 72.4002 × 56.388 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| EINK1 | EINK_EPD0231EINK_270IN | 13 → SCLK_3V, 14 → MOSI_3V | Signal names on the same device | [B1](../../../functional_block_display_eink/example/example_0010/README.md) |
| IC1 | 74HCT245DW | 2 → SCLK, 3 → MOSI, 17 → MOSI_3V, 18 → SCLK_3V | Signal names on the same device | [B4](../../../functional_block_communication_buffer_74hct245/example/example_0002/README.md) |
| JP2 | HEADER-1X13 | 4 → SCLK, 5 → MISO, 6 → MOSI | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_0047/README.md) |
| U4 | 23K256-I/SN | 2 → MISO, 5 → MOSI_3V, 6 → SCLK_3V | Signal names on the same device | [B11](../../../functional_block_memory_sram_spi/example/example_0004/README.md) |
| X1 | MICROSD | 3 → MOSI_3V, 5 → SCLK_3V, 7 → MISO | Signal names on the same connector | [B10](../../../functional_block_memory_removable/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 2.7in Tri Color e Ink Display](summary.svg)](summary.svg)
<!-- atlas-category:end -->
