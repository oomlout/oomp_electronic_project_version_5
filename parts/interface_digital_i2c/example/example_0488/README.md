<!-- atlas-category:start -->
# I²C · Red Board Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0488 · 789ec8

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | QWIIC_RIGHT_ANGLE | 3 → LV_SDA, 4 → LV_SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0177/README.md) |
| JP12 | DNP | 1 → A5/SCL, 2 → A4/SDA | Signal names on the same connector | [B39](../../../functional_block_connector_header_arduino/example/example_0021/README.md) |
| JP13 | CONN_06SMD-STRAIGHT-COMBO-FEMALE | 5 → A4/SDA, 6 → A5/SCL | Signal names on the same connector | [B35](../../../functional_block_connector_header_arduino/example/example_0017/README.md) |
| JP18 | DNP | 5 → A4/SDA, 6 → A5/SCL | Signal names on the same connector | [B41](../../../functional_block_connector_header_arduino/example/example_0023/README.md) |
| JP2 | CONN_10SMD_COMBO-FEMALE | 1A → A5/SCL, 1B → A5/SCL, 2A → A4/SDA, 2B → A4/SDA | Signal names on the same connector | [B37](../../../functional_block_connector_header_arduino/example/example_0019/README.md) |
| U4 | ATMEGA328P_TQFP | 27 → A4/SDA, 28 → A5/SCL | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atmega328/example/example_0029/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Red Board Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
