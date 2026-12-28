<!-- atlas-category:start -->
# I²C · Adafruit 1.3in 128x64 OLED STEMMA QT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0965 · f2a7ab

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3in_128x64_oled_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3in_128x64_oled_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0100/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0100/README.md) |
| JP2 | HEADER-1X870MIL | 1 → SDA, 2 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0100/README.md) |
| Q2 | BSS138 | 3 → SDA, 4 → D1/MOSI/SDA1_3.3V, 6 → SCL | Signal names on the same device | [B6](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0026/README.md) |
| R3 | 10K | 5 → D1/MOSI/SDA1_3.3V, 6 → SDA, 8 → SCL | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0145/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit 1.3in 128x64 OLED STEMMA QT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
