<!-- atlas-category:start -->
# I²C · Adafruit MCP2222 Breakout - General Purpose USB to GPIO/SPI/I2C - Stemma QT / Qwiic

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0215 · 33555c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 33.0208 × 17.7815 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0045/README.md) |
| IC1 | MCP2222-I/REB | 19 → SDA, 20 → SCL | Signal names on the same device | [B8](../../../functional_block_communication_usb_bridge_mcp2222/example/example_0001/README.md) |
| JP2 | POWER/I2C/CS | 5 → SCL, 6 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0045/README.md) |
| R9 | 10K | 5 → SCL, 6 → SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0066/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit MCP2222 Breakout - General Purpose USB to GPIO/SPI/I2C - Stemma QT / Qwiic](summary.svg)](summary.svg)
<!-- atlas-category:end -->
