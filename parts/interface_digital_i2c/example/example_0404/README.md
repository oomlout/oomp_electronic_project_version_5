<!-- atlas-category:start -->
# I²C · Red Board Turbo

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0404 · 639bac

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0093/README.md) |
| JP7 | ARDUINO_UNO_R3LOCK_HOLES | SCL → SCL, SDA → SDA | Signal names on the same connector | [B24](../../../functional_block_connector_arduino/example/example_0042/README.md) |
| U4 | ATSAMD21G-A | 31 → SDA, 32 → SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Red Board Turbo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
