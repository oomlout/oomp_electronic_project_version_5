<!-- atlas-category:start -->
# I²C · Adafruit IS31 FL3741 Matrix

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0759 · baccbe

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_is31_fl3741_pcb_adafruit_is31_fl3741_matrix_current/README.md) · [Board pattern](../../../board_pattern_lighting_matrix/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_is31_fl3741_pcb_adafruit_is31_fl3741_matrix_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 39 × 51.08 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0152/README.md) |
| CONN2 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0152/README.md) |
| JP5 | HEADER-1X7THICKER | 3 → SCL, 4 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0152/README.md) |
| R7 | 4.7K | 7 → SDA, 8 → SCL | Signal names on the same device | [B9](../../../functional_block_configuration_resistor_network/example/example_0233/README.md) |
| X1 | IS31FL3741 | 9 → SDA, 10 → SCL | Signal names on the same connector | [B1](../../../functional_block_lighting_driver_is31fl3741/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit IS31 FL3741 Matrix](summary.svg)](summary.svg)
<!-- atlas-category:end -->
