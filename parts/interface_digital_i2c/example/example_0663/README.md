<!-- atlas-category:start -->
# I²C · Adafruit DS2484 I2 C to 1 Wire Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0663 · a5277a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ds2484_i2_c_to_1_wire_bus_adapter_breakout_pcb_adafruit_ds2484_i2_c_to_1_wire_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_one_wire/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ds2484_i2_c_to_1_wire_bus_adapter_breakout_pcb_adafruit_ds2484_i2_c_to_1_wire_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0131/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0131/README.md) |
| IC1 | DS248XR | 2 → SDA, 3 → SCL | Signal names on the same device | [B6](../../../functional_block_communication_one_wire_bridge/example/example_0002/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0131/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit DS2484 I2 C to 1 Wire Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
