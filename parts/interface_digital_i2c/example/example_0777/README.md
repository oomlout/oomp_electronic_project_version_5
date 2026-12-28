<!-- atlas-category:start -->
# I²C · Adafruit ISO1540

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0777 · bec5fd

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_iso1540_pcb_adafruit_iso1540_current/README.md) · [Board pattern](../../../board_pattern_interface_isolation_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_iso1540_pcb_adafruit_iso1540_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA1, 4 → SCL1 | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0156/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA2, 4 → SCL2 | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0157/README.md) |
| JP1 | HEADER-1X4ROUND | 2 → SDA1, 3 → SCL1 | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0156/README.md) |
| JP2 | HEADER-1X4ROUND | 2 → SCL2, 3 → SDA2 | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0157/README.md) |
| R1 | 10K | 2 → SDA1, 3 → SCL1 | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0242/README.md) |
| R2 | 10K | 2 → SDA2, 3 → SCL2 | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0243/README.md) |
| X1 | ISO154X | 2 → SDA1, 3 → SCL1, 6 → SCL2, 7 → SDA2 | Signal names on the same connector | [B5](../../../functional_block_communication_i2c_isolator/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ISO1540](summary.svg)](summary.svg)
<!-- atlas-category:end -->
