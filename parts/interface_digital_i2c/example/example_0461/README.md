<!-- atlas-category:start -->
# I²C · Adafruit AD5693 R Breakout Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0461 · 728496

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ad5693_r_breakout_board_pcb_adafruit_ad5693_r_breakout_board_current/README.md) · [Board pattern](../../../board_pattern_analog_dac/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ad5693_r_breakout_board_pcb_adafruit_ad5693_r_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0089/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0089/README.md) |
| IC2 | AD5693R_10PIN_RMZ | 7 → SCL, 8 → SDA | Signal names on the same device | [B1](../../../functional_block_analog_converter_ad5693r/example/example_0001/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0089/README.md) |
| R1 | 10K Pack | 3 → SDA, 4 → SCL | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0134/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit AD5693 R Breakout Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
