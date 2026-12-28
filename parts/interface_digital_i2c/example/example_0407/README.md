<!-- atlas-category:start -->
# I²C · Adafruit I2 C QT Rotary Encoder

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0407 · 640186

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_i2_c_qt_rotary_encoder_pcb_adafruit_i2_c_qt_rotary_encoder_current/README.md) · [Board pattern](../../../board_pattern_input_encoder_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_i2_c_qt_rotary_encoder_pcb_adafruit_i2_c_qt_rotary_encoder_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| IC1 | ATSAMD09D14A-MU | 15 → SDA_3V, 16 → SCL_3V | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd09d14amu/example/example_0004/README.md) |
| JP2 | HEADER-1X670MIL | 4 → SCL, 5 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| Q2 | BSS138 | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B6](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| R6 | 10K | 5 → SCL_3V, 6 → SCL, 7 → SDA_3V, 8 → SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0107/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit I2 C QT Rotary Encoder](summary.svg)](summary.svg)
<!-- atlas-category:end -->
