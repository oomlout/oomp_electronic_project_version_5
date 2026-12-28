<!-- atlas-category:start -->
# I²C · Red Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0176 · 28b546

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_red_board_red_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_red_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP13 | AD | 5A → AD4/SDA, 5B → AD4/SDA, 6A → AD5/SCL, 6B → AD5/SCL | Signal names on the same connector | [B28](../../../functional_block_connector_header/example/example_2894/README.md) |
| JP2 | M10SMD_COMBO | 1A → AD5/SCL, 1B → AD5/SCL, 2A → AD4/SDA, 2B → AD4/SDA | Signal names on the same connector | [B32](../../../functional_block_connector_header_arduino/example/example_0013/README.md) |
| U4 | ATMEGA328P_TQFP | 27 → AD4/SDA, 28 → AD5/SCL | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Red Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
