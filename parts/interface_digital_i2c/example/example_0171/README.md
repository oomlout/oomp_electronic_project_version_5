<!-- atlas-category:start -->
# I²C · Qwiic Button

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0171 · 27913e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_button_qwiic_button_current/README.md) · [Board pattern](../../../board_pattern_input_button_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_button_qwiic_button_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_041X04_NO_SILK | 1 → SCL, 2 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0041/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0041/README.md) |
| J3 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0041/README.md) |
| J7 | ISP | 3 → SCL, 4 → SDA | Signal names on the same connector | [B13](../../../functional_block_programming_debug_port/example/example_0022/README.md) |
| JP3 | JUMPER-SMT_3_2-NC_TRACE_SILK | 1 → SCL_PU1, 3 → SDA_PU1 | Signal names on the same device | [B3](../../../functional_block_communication_i2c_pullups/example/example_0134/README.md) |
| U4 | ATTINY84-ARDUINO | 7 → SDA, 9 → SCL | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_attiny84/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic Button](summary.svg)](summary.svg)
<!-- atlas-category:end -->
