<!-- atlas-category:start -->
# SPI · Adafruit 1.54in e Ink Breakout with EYESPI

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0129 · 4b0ba4

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| EINK1 | EINK_24PIN_154IN | 13 → SCLK_3V, 14 → MOSI_3V | Signal names on the same device | [B1](../../../functional_block_display_eink/example/example_0009/README.md) |
| JP2 | HEADER-1X13 | 4 → SCLK, 5 → MISO, 6 → MOSI | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_0047/README.md) |
| U1 | 74LVC245 | 7 → MOSI, 8 → SCLK, 12 → SCLK_3V, 13 → MOSI_3V | Signal names on the same device | [B10](../../../functional_block_level_translation_integrated_74lvc245/example/example_0007/README.md) |
| U4 | 23K640-I/SN | 2 → MISO, 5 → MOSI_3V, 6 → SCLK_3V | Signal names on the same device | [B12](../../../functional_block_memory_sram_spi/example/example_0001/README.md) |
| X1 | EYE_SPI_DISPLAY_FLIP | 4 → SCLK, 5 → MOSI, 6 → MISO | Signal names on the same connector | [B8](../../../functional_block_connector_fpc_eyespi/example/example_0003/README.md) |
| X2 | MICROSD | 3 → MOSI_3V, 5 → SCLK_3V, 7 → MISO | Signal names on the same connector | [B11](../../../functional_block_memory_removable/example/example_0020/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 1.54in e Ink Breakout with EYESPI](summary.svg)](summary.svg)
<!-- atlas-category:end -->
