<!-- atlas-category:start -->
# SPI · Adafruit 1.3in 128x64 OLED STEMMA QT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0421 · f2a7ab

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3in_128x64_oled_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3in_128x64_oled_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| Q2 | BSS138 | 1 → D0/SCLK/SCK_3.3V, 4 → D1/MOSI/SDA1_3.3V | Signal names on the same device | [B6](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0026/README.md) |
| R3 | 10K | 5 → D1/MOSI/SDA1_3.3V, 7 → D0/SCLK/SCK_3.3V | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0145/README.md) |
| U1 | UG-2864HSWEG01 | 18 → D0/SCLK/SCK_3.3V, 19 → D1/MOSI/SDA1_3.3V | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit 1.3in 128x64 OLED STEMMA QT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
