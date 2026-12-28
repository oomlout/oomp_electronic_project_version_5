<!-- atlas-category:start -->
# I²C · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0991 · f86e88

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0194/README.md) |
| JP13 | CONN_06SMD-STRAIGHT-COMBO-FEMALE | 5 → SDA, 6 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0194/README.md) |
| JP2 | CONN_10SMD_COMBO-FEMALE | 1A → SCL, 1B → SCL, 2A → SDA, 2B → SDA | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0194/README.md) |
| U4 | FE310 | 36 → SDA, 37 → SCL | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_fe310/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Red Five](summary.svg)](summary.svg)
<!-- atlas-category:end -->
