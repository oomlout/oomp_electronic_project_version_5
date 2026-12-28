<!-- atlas-category:start -->
# SPI · Adafruit e Ink Breakout Friend

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0332 · b95aa8

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0029/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 34.3002 × 21.59 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| EINK2 | EINK_24PIN_CONNECTOR | 13 → SCLK_3V, 14 → MOSI_3V | Signal names on the same device | [B1](../../../functional_block_display_eink/example/example_0013/README.md) |
| JP1 | HEADER-1X1276MIL | 4 → SCLK, 5 → MISO, 6 → MOSI | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_0960/README.md) |
| U1 | 74LCX245 | 2 → SCLK, 3 → MOSI, 17 → MOSI_3V, 18 → SCLK_3V | Signal names on the same device | [B4](../../../functional_block_communication_buffer_74lcx245/example/example_0001/README.md) |
| U4 | 23K256-I/SN | 2 → MISO, 5 → MOSI_3V, 6 → SCLK_3V | Signal names on the same device | [B9](../../../functional_block_memory_sram_spi/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit e Ink Breakout Friend](summary.svg)](summary.svg)
<!-- atlas-category:end -->
