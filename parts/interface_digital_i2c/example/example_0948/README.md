<!-- atlas-category:start -->
# I²C · Adafruit ATtiny8x7 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0948 · ee2afd

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_attiny8x7_breakout_pcb_adafruit_attiny8x7_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0030/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_attiny8x7_breakout_pcb_adafruit_attiny8x7_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 12.7 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0192/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0192/README.md) |
| IC2 | ATTINY8X7-MU | 15 → SDA, 16 → SCL | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_attiny8/example/example_0007/README.md) |
| JP3 | HEADER-1X1276MIL | 11 → SDA, 12 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0192/README.md) |
| R6 | 10K | 7 → SDA, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0287/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ATtiny8x7 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
