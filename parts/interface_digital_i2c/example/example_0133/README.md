<!-- atlas-category:start -->
# I²C · Adafruit DS2482 S 800 Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0133 · 1d2135

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ds2482_s_800_breakout_pcb_adafruit_ds2482_s_800_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_one_wire/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ds2482_s_800_breakout_pcb_adafruit_ds2482_s_800_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0029/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0029/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0029/README.md) |
| R3 | 10K Pack | 6 → SCL, 7 → SDA | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0043/README.md) |
| X1 | DS2482-800 | 2 → SCL, 3 → SDA | Signal names on the same connector | [B5](../../../functional_block_communication_one_wire_bridge/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit DS2482 S 800 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
