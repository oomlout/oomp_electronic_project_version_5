<!-- atlas-category:start -->
# SPI · 128x64 Mono OLED PCB v2

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0088 · 34505c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_128x64_monochrome_oled_pcb_128x64_mono_oled_v2_current/README.md) · [Board pattern](../../../board_pattern_display_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_128x64_monochrome_oled_pcb_128x64_mono_oled_v2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38 × 28.5083 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X870MIL | 1 → D1/MOSI/SDA_5.0V, 2 → D0/SCLK/SCK_5.0V | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_0308/README.md) |
| U1 | UG-2864HSWEG01 | 18 → D0/SCLK/SCK_3.3V, 19 → D1/MOSI/SDA1_3.3V | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on 128x64 Mono OLED PCB v2](summary.svg)](summary.svg)
<!-- atlas-category:end -->
