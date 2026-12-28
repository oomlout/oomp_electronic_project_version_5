<!-- atlas-category:start -->
# I²C · Qwiic Joystick

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0655 · a3d564

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_joystick_qwiic_joystick_current/README.md) · [Board pattern](../../../board_pattern_input_joystick_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_joystick_qwiic_joystick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0134/README.md) |
| J2 | CONN_041X04_NO_SILK | 1 → SCL, 2 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0134/README.md) |
| J4 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0134/README.md) |
| J6 | AVR_SPI_PROG_3X2TESTPOINTS | 3 → SCL, 4 → SDA | Signal names on the same connector | [B7](../../../functional_block_programming_debug_port/example/example_0041/README.md) |
| U2 | ATTINY85 | 5 → SDA, 7 → SCL | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_attiny85/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic Joystick](summary.svg)](summary.svg)
<!-- atlas-category:end -->
