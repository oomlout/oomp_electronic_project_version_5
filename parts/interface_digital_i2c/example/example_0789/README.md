<!-- atlas-category:start -->
# I²C · PCA9546 STEMMA QT

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0789 · c20efe

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pca9546_pcb_pca9546_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_multiplexer/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pca9546_pcb_pca9546_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_stemma_qt/example/example_0164/README.md) |
| JP1 | HEADER-1X570MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_stemma_qt/example/example_0164/README.md) |
| Q2 | BSS138 | 1 → SCL_IO, 3 → SDA, 4 → SDA_IO, 6 → SCL | Signal names on the same device | [B10](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0044/README.md) |
| R7 | 10K Pack | 5 → SCL, 6 → SCL_IO, 7 → SDA, 8 → SDA_IO | Signal names on the same device | [B7](../../../functional_block_configuration_resistor_network/example/example_0249/README.md) |
| U3 | PCA9546 TSSOP | 14 → SCL_IO, 15 → SDA_IO | Signal names on the same device | [B1](../../../functional_block_communication_i2c_multiplexer_pca9546/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on PCA9546 STEMMA QT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
