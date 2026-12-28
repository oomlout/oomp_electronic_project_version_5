<!-- atlas-category:start -->
# SPI · Adafruit Monochrome 1.12in 128x128 OLED

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0409 · ee9b72

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_12in_128x128_oled_pcb_adafruit_monochrome_1_12in_128x128_oled_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_12in_128x128_oled_pcb_adafruit_monochrome_1_12in_128x128_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 40.64 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| Q2 | BSS138 | 1 → D0/SCLK/SCK_3.3V, 4 → D1/MOSI/SDA1_3.3V | Signal names on the same device | [B7](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0026/README.md) |
| R3 | 10K | 5 → D1/MOSI/SDA1_3.3V, 7 → D0/SCLK/SCK_3.3V | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0145/README.md) |
| X2 | OLED_1.12_128X128_MONO | 13 → D0/SCLK/SCK_3.3V, 14 → D1/MOSI/SDA1_3.3V | Signal names on the same connector | [B1](../../../functional_block_display_panel_oled/example/example_0016/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Monochrome 1.12in 128x128 OLED](summary.svg)](summary.svg)
<!-- atlas-category:end -->
