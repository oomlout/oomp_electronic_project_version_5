<!-- atlas-category:start -->
# I²C · Adafruit QT 5 3 V Shifter

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0885 · de6f60

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qt_5_3_v_shifter_pcb_adafruit_qt_5_3_v_shifter_current/README.md) · [Board pattern](../../../board_pattern_interface_level_translation/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qt_5_3_v_shifter_pcb_adafruit_qt_5_3_v_shifter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0182/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA_3V, 4 → SCL_3V | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0183/README.md) |
| JP2 | HEADER-1X576MIL | 4 → SCL, 5 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0182/README.md) |
| JP3 | HEADER-1X576MIL | 4 → SCL_3V, 5 → SDA_3V | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0183/README.md) |
| Q2 | BSS138 | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| R3 | 10K Pack | 5 → SDA_3V, 6 → SDA, 7 → SCL_3V, 8 → SCL | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0048/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit QT 5 3 V Shifter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
