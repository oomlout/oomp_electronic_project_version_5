<!-- atlas-category:start -->
# I²C · Adafruit I2 C to 8 Channel Solenoid Driver

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0575 · 8e789c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_i2_c_to_8_channel_solenoid_driver_pcb_adafruit_i2_c_to_8_channel_solenoid_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_solenoid/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_i2_c_to_8_channel_solenoid_driver_pcb_adafruit_i2_c_to_8_channel_solenoid_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 27.94 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B9](../../../functional_block_connector_i2c_stemma_qt/example/example_0112/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B9](../../../functional_block_connector_i2c_stemma_qt/example/example_0112/README.md) |
| IC1 | MCP23017ML | 8 → SCL, 9 → SDA | Signal names on the same device | [B40](../../../functional_block_interface_io_expander_mcp23017/example/example_0001/README.md) |
| JP3 | HEADER-1X4ROUND | 3 → SCL, 4 → SDA | Signal names on the same connector | [B9](../../../functional_block_connector_i2c_stemma_qt/example/example_0112/README.md) |
| R3 | 10K Pack | 7 → SDA, 8 → SCL | Signal names on the same device | [B10](../../../functional_block_configuration_resistor_network/example/example_0169/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit I2 C to 8 Channel Solenoid Driver](summary.svg)](summary.svg)
<!-- atlas-category:end -->
