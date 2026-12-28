<!-- atlas-category:start -->
# SPI · Adafruit e Ink Feather Friend

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0223 · 7ed2bc

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/README.md) · [Board pattern](../../../board_pattern_host_shield_feather_eink/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| EINK1 | EINK_24PIN_CONNECTOR | 13 → SCLK, 14 → MOSI | Signal names on the same device | [B5](../../../functional_block_display_eink/example/example_0012/README.md) |
| JP1 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCLK | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_0628/README.md) |
| MS1 | FEATHERWING_NOHOLES | 11 → SCLK, 12 → MOSI, 13 → MISO | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0626/README.md) |
| U4 | 23K256-I/SN | 2 → MISO, 5 → MOSI, 6 → SCLK | Signal names on the same device | [B2](../../../functional_block_memory_sram/example/example_0001/README.md) |
| X1 | MICROSD | 3 → MOSI, 5 → SCLK, 7 → MISO | Signal names on the same connector | [B3](../../../functional_block_memory_removable/example/example_0027/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit e Ink Feather Friend](summary.svg)](summary.svg)
<!-- atlas-category:end -->
