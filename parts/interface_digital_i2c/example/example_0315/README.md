<!-- atlas-category:start -->
# I²C · Qwiic keypad

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0315 · 4c8425

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_keypad_qwiic_keypad_current/README.md) · [Board pattern](../../../board_pattern_input_keypad_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_keypad_qwiic_keypad_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0191/README.md) |
| J3 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0191/README.md) |
| J4 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0191/README.md) |
| J6 | AVR_SPI_PROG_3X2TESTPOINTS | 3 → SCL, 4 → SDA | Signal names on the same connector | [B11](../../../functional_block_programming_debug_port/example/example_0028/README.md) |
| U1 | ATTINY84 | 7 → SDA, 9 → SCL | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_attiny84/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic keypad](summary.svg)](summary.svg)
<!-- atlas-category:end -->
