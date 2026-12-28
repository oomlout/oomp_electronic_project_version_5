<!-- atlas-category:start -->
# I²C · Adafruit DS3502

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0787 · c19253

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ds3502_pcb_adafruit_ds3502_current/README.md) · [Board pattern](../../../board_pattern_analog_potentiometer/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ds3502_pcb_adafruit_ds3502_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0160/README.md) |
| CONN2 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0160/README.md) |
| JP2 | HEADER-1X6ROUND | 3 → SCL, 4 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0160/README.md) |
| R5 | 10K | 3 → SDA, 4 → SCL | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0248/README.md) |
| U$1 | DS3502 | 1 → SDA, 10 → SCL | Signal names on the same device | [B1](../../../functional_block_analog_potentiometer_ds3502/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit DS3502](summary.svg)](summary.svg)
<!-- atlas-category:end -->
