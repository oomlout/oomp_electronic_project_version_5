<!-- atlas-category:start -->
# I²C · Adafruit BNO08x

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0481 · 768ce9

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bno08x_pcb_adafruit_bno08x_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bno08x_pcb_adafruit_bno08x_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0092/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0092/README.md) |
| JP1 | HEADER-1X670MIL | 4 → SCL/SCK/RX, 5 → SDA/MISO/TX | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0092/README.md) |
| Q2 | BSS138 | 1 → SCL_3V, 3 → SDA/MISO/TX, 4 → SDA_3V, 6 → SCL/SCK/RX | Signal names on the same device | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0025/README.md) |
| R3 | 10K | 4 → SCL_3V, 6 → SDA_3V | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0137/README.md) |
| R4 | 10K | 3 → SDA/MISO/TX, 4 → SCL/SCK/RX | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0138/README.md) |
| U1 | BNO080 | 19 → SCL_3V, 20 → SDA_3V | Signal names on the same device | [B7](../../../functional_block_sensor_motion_bno080/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit BNO08x](summary.svg)](summary.svg)
<!-- atlas-category:end -->
