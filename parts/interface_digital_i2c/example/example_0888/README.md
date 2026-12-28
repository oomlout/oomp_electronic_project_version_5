<!-- atlas-category:start -->
# I²C · Adafruit STEMMA QT Booster Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0888 · df79ad

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qt_3_v_to_5_v_level_booster_pcb_adafruit_stemma_qt_booster_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qt_3_v_to_5_v_level_booster_pcb_adafruit_stemma_qt_booster_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA_5V, 4 → SCL_5V | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0184/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA_LV, 4 → SCL_LV | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0185/README.md) |
| JP2 | HEADER-1X576MIL | 4 → SCL_5V, 5 → SDA_5V | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0184/README.md) |
| JP3 | HEADER-1X576MIL | 4 → SCL_LV, 5 → SDA_LV | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0185/README.md) |
| Q2 | BSS138 | 1 → SCL_LV, 3 → SDA_5V, 4 → SDA_LV, 6 → SCL_5V | Signal names on the same device | [B6](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0048/README.md) |
| R3 | 10K Pack | 5 → SDA_LV, 6 → SDA_5V, 7 → SCL_LV, 8 → SCL_5V | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0271/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit STEMMA QT Booster Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
