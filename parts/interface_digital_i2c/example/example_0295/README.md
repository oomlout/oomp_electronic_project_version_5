<!-- atlas-category:start -->
# I²C · Adafruit Grayscale 1.5 inch 128x128 OLED

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0295 · 480c7c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 46.99 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0100/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0100/README.md) |
| JP2 | HEADER-1X870MIL | 1 → SDA, 2 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0100/README.md) |
| Q2 | BSS138 | 3 → SDA, 4 → D1/MOSI/SDA1_3.3V, 6 → SCL | Signal names on the same device | [B7](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0026/README.md) |
| R3 | 10K | 5 → D1/MOSI/SDA1_3.3V, 6 → SDA, 8 → SCL | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0145/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Grayscale 1.5 inch 128x128 OLED](summary.svg)](summary.svg)
<!-- atlas-category:end -->
