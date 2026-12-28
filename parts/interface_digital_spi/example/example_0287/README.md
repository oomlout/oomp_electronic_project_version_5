<!-- atlas-category:start -->
# SPI · Adafruit 3.5in 480x320 Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0287 · a67888

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_3_5in_tft_featherwing_pcb_adafruit_3_5in_480x320_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_3_5in_tft_featherwing_pcb_adafruit_3_5in_480x320_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 66.04 × 85.344 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| MS2 | FEATHERWING_SMTDUAL | 11 → SCLK, 12 → MOSI, 13 → MISO, 11' → SCLK, 12' → MOSI, 13' → MISO | Signal names on the same connector | [B13](../../../functional_block_connector_feather/example/example_0019/README.md) |
| U2 | STMPE811 | 3 → MISO, 4 → SCLK, 7 → MOSI | Signal names on the same device | [B16](../../../functional_block_input_touch/example/example_0003/README.md) |
| X1 | MicroSD | 3 → MOSI, 5 → SCLK, 7 → MISO | Signal names on the same connector | [B17](../../../functional_block_memory_removable/example/example_0040/README.md) |
| X2 | 3.5" TFT | 33 → MISO, 34 → MOSI, 36 → SCLK | Signal names on the same connector | [B4](../../../functional_block_display_panel/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 3.5in 480x320 Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
