<!-- atlas-category:start -->
# I²C · Adafruit LTC4311 I2 C Extender

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0444 · 6f33b2

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ltc4311_pcb_adafruit_ltc4311_i2_c_extender_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ltc4311_pcb_adafruit_ltc4311_i2_c_extender_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0085/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0085/README.md) |
| IC1 | LTC4311_SC70 | 4 → SDA, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_communication_i2c_accelerator/example/example_0001/README.md) |
| JP2 | HEADER-1X570MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0085/README.md) |
| R3 | 10K | 1 → SDA, 2 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0126/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit LTC4311 I2 C Extender](summary.svg)](summary.svg)
<!-- atlas-category:end -->
